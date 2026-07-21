from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Farm, HubContract
from app.schemas.schemas import ContractCreate, ContractResponse

router = APIRouter()

@router.post("/farms/{farm_id}/contracts", response_model=ContractResponse, status_code=status.HTTP_201_CREATED)
def create_contract(
    farm_id: UUID,
    contract_in: ContractCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    farm = db.query(Farm).filter(Farm.id == farm_id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
        
    if farm.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to add contracts to this farm")
        
    contract = HubContract(
        farm_id=farm_id,
        hub_name=contract_in.hub_name,
        contract_name=contract_in.contract_name,
        product_type=contract_in.product_type,
        committed_volume=contract_in.committed_volume,
        daily_due_volume=contract_in.daily_due_volume,
        volume_unit=contract_in.volume_unit,
        price_per_unit=contract_in.price_per_unit,
        collection_schedule=contract_in.collection_schedule,
        contract_start_date=contract_in.contract_start_date,
        contract_end_date=contract_in.contract_end_date,
        contract_status="active"
    )
    db.add(contract)
    db.commit()
    db.refresh(contract)
    return contract

@router.get("/farms/{farm_id}/contracts", response_model=List[ContractResponse])
def get_farm_contracts(farm_id: UUID, db: Session = Depends(get_db)):
    contracts = db.query(HubContract).filter(HubContract.farm_id == farm_id).all()
    return contracts

@router.put("/contracts/{id}", response_model=ContractResponse)
def update_contract(
    id: UUID,
    contract_in: ContractCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    contract = db.query(HubContract).filter(HubContract.id == id).first()
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")
        
    farm = db.query(Farm).filter(Farm.id == contract.farm_id).first()
    if not farm or farm.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to edit this contract")
        
    for var, value in vars(contract_in).items():
        if value is not None:
            setattr(contract, var, value)
            
    db.commit()
    db.refresh(contract)
    return contract

@router.delete("/contracts/{id}", status_code=status.HTTP_200_OK)
def delete_contract(
    id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    contract = db.query(HubContract).filter(HubContract.id == id).first()
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")
        
    farm = db.query(Farm).filter(Farm.id == contract.farm_id).first()
    if not farm or farm.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this contract")
        
    db.delete(contract)
    db.commit()
    return {"message": "Contract deleted successfully"}
