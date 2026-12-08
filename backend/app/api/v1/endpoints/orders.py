from typing import List
import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.core.database import get_db
from app.infrastructure.db.models import Order, OrderItem, Dish
from app.schemas.order_schema import OrderCreateDTO, OrderResponseDTO, OrderItemCreateDTO
from app.domain.services.etd_calculator import etd_calculator
from app.domain.services.whatsapp_builder import whatsapp_order_builder

router = APIRouter()

@router.post("/", response_model=OrderResponseDTO)
async def create_and_dispatch_order(
    order_data: OrderCreateDTO,
    db: AsyncSession = Depends(get_db)
):
    """
    Tạo đơn hàng mới, tính toán ETD tự động và tạo payload tin nhắn WhatsApp/SMS.
    """
    if not order_data.items:
        raise HTTPException(status_code=400, detail="Đơn hàng phải có ít nhất một món ăn")

    # Generate unique Order ID
    order_id = f"ORD-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"

    # Calculate total and prepare items for ETD using real prep_time_minutes from DB
    total_amount = sum(it.quantity * it.unit_price for it in order_data.items)
    dish_ids = [it.dish_id for it in order_data.items]
    dishes_res = await db.execute(select(Dish).where(Dish.id.in_(dish_ids)))
    prep_map = {d.id: d.prep_time_minutes for d in dishes_res.scalars().all()}

    cart_items_for_etd = [
        {"prep_time_minutes": prep_map.get(it.dish_id, 10), "quantity": it.quantity}
        for it in order_data.items
    ]
    estimated_prep_time = etd_calculator.calculate_etd(cart_items_for_etd, kitchen_queue_depth=1)

    # Build WhatsApp / SMS Message Payload
    formatted_msg = whatsapp_order_builder.build_order_message(
        order_id=order_id,
        order_data=order_data,
        estimated_prep_time=estimated_prep_time,
        total_amount=total_amount
    )
    whatsapp_url, sms_url = whatsapp_order_builder.generate_dispatch_links(
        merchant_phone=order_data.merchant_phone,
        formatted_message=formatted_msg
    )

    # Persist in Database
    db_order = Order(
        id=order_id,
        customer_phone=order_data.customer_phone,
        customer_name=order_data.customer_name,
        merchant_phone=order_data.merchant_phone,
        status="CREATED",
        total_amount=total_amount,
        estimated_prep_time_minutes=estimated_prep_time,
        delivery_type=order_data.delivery_type,
        address_or_table=order_data.address_or_table,
        order_notes=order_data.order_notes,
        whatsapp_payload=whatsapp_url,
        created_at=datetime.now(timezone.utc)
    )
    db.add(db_order)

    for it in order_data.items:
        db_item = OrderItem(
            id=str(uuid.uuid4()),
            order_id=order_id,
            dish_id=it.dish_id,
            dish_name=it.dish_name,
            quantity=it.quantity,
            unit_price=it.unit_price,
            note=it.note
        )
        db.add(db_item)

    await db.commit()

    return OrderResponseDTO(
        order_id=order_id,
        customer_phone=order_data.customer_phone,
        customer_name=order_data.customer_name,
        merchant_phone=order_data.merchant_phone,
        status="CREATED",
        total_amount=total_amount,
        estimated_prep_time_minutes=estimated_prep_time,
        delivery_type=order_data.delivery_type,
        address_or_table=order_data.address_or_table,
        order_notes=order_data.order_notes,
        formatted_message=formatted_msg,
        whatsapp_url=whatsapp_url,
        sms_url=sms_url,
        created_at=db_order.created_at,
        items=order_data.items
    )

def _build_order_response(order: Order, items: List[OrderItem]) -> OrderResponseDTO:
    items_dto = [
        OrderItemCreateDTO(
            dish_id=it.dish_id,
            dish_name=it.dish_name,
            quantity=it.quantity,
            unit_price=it.unit_price,
            note=it.note
        )
        for it in items
    ]
    order_create_like = OrderCreateDTO(
        customer_phone=order.customer_phone,
        customer_name=order.customer_name or "Khách hàng",
        merchant_phone=order.merchant_phone or "0987654321",
        delivery_type=order.delivery_type or "DineIn",
        address_or_table=order.address_or_table or "Bàn 1",
        order_notes=order.order_notes,
        items=items_dto
    )
    formatted_msg = whatsapp_order_builder.build_order_message(
        order_id=order.id,
        order_data=order_create_like,
        estimated_prep_time=order.estimated_prep_time_minutes,
        total_amount=order.total_amount
    )
    whatsapp_url, sms_url = whatsapp_order_builder.generate_dispatch_links(
        merchant_phone=order_create_like.merchant_phone,
        formatted_message=formatted_msg
    )
    return OrderResponseDTO(
        order_id=order.id,
        customer_phone=order.customer_phone,
        customer_name=order.customer_name or "Khách hàng",
        merchant_phone=order.merchant_phone or "0987654321",
        status=order.status,
        total_amount=order.total_amount,
        estimated_prep_time_minutes=order.estimated_prep_time_minutes,
        delivery_type=order.delivery_type or "DineIn",
        address_or_table=order.address_or_table or "Bàn 1",
        order_notes=order.order_notes,
        formatted_message=formatted_msg,
        whatsapp_url=order.whatsapp_payload or whatsapp_url,
        sms_url=sms_url,
        created_at=order.created_at,
        items=items_dto
    )


@router.get("/history/by-phone/{customer_phone}", response_model=List[OrderResponseDTO])
async def get_orders_by_phone(customer_phone: str, db: AsyncSession = Depends(get_db)):
    """Lấy tối đa 10 đơn hàng gần nhất của khách hàng theo số điện thoại từ DB."""
    result = await db.execute(
        select(Order)
        .where(Order.customer_phone == customer_phone)
        .order_by(desc(Order.created_at))
        .limit(10)
    )
    orders = result.scalars().all()
    responses: List[OrderResponseDTO] = []
    for order in orders:
        items_result = await db.execute(select(OrderItem).where(OrderItem.order_id == order.id))
        responses.append(_build_order_response(order, items_result.scalars().all()))
    return responses


@router.get("/{order_id}", response_model=OrderResponseDTO)
async def get_order_details(order_id: str, db: AsyncSession = Depends(get_db)):
    """Lấy thông tin chi tiết đơn hàng theo Order ID (đầy đủ tin nhắn WhatsApp/SMS để khôi phục sau F5)."""
    result = await db.execute(select(Order).where(Order.id == order_id))
    order = result.scalars().first()
    if not order:
        raise HTTPException(status_code=404, detail="Không tìm thấy đơn hàng")

    items_result = await db.execute(select(OrderItem).where(OrderItem.order_id == order_id))
    items = items_result.scalars().all()
    return _build_order_response(order, items)

