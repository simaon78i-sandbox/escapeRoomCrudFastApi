from fastapi import status,HTTPException,Path,APIRouter
from data import data_handling
from models.models import Booking

router = APIRouter()

@router.post('/bookings',status_code=status.HTTP_201_CREATED)
def insert_booking(booking:Booking):
    try:
        res = data_handling.check_time(booking)
        if res:
            data_handling.insert(booking)
    except Exception as e:
        raise HTTPException(status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not res:
        raise HTTPException(status_code = status.HTTP_409_CONFLICT,detail = "already booking in this time.")
    if res ==-1:
        raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,detail = "booking cannot be in the past.")

    
@router.get('/bookings',status_code=status.HTTP_200_OK)
def get_all_bookings():
    try:
        return data_handling.get_all('bookings')
    except Exception as e:
        raise HTTPException(status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,detail = f"Internal server error:{e}")
    
@router.get('/bookings/{id}',status_code=status.HTTP_200_OK)
def get_booking_by_id(id:int=Path(gt=0)):
    try:
        res = data_handling.get_value_by_id(id,'bookings')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="booking not found.")
    return res

@router.patch('/bookings/{id}/cancel',status_code=status.HTTP_200_OK)
def cancel_booking(id:int=Path(gt=0)):
    try:
        res = data_handling.patch(id,'bookings')
    except Exception as e:
        raise HTTPException(status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,detail = f"Internal server error:{e}")
    if not res:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail = f"booking not found.")

