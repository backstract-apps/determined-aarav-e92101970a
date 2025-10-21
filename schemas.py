from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Pets(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    species: Optional[str]=None
    breed: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    gender: Optional[str]=None
    weight_kg: Optional[float]=None
    microchip_id: Optional[str]=None
    profile_picture_url: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadPets(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    species: Optional[str]=None
    breed: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    gender: Optional[str]=None
    weight_kg: Optional[float]=None
    microchip_id: Optional[str]=None
    profile_picture_url: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Veterinarians(BaseModel):
    clinic_name: Optional[str]=None
    vet_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    notes: Optional[str]=None
    is_preferred: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadVeterinarians(BaseModel):
    clinic_name: Optional[str]=None
    vet_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    notes: Optional[str]=None
    is_preferred: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MedicalRecords(BaseModel):
    pet_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    record_date: Optional[Any]=None
    record_type: Optional[str]=None
    diagnosis: Optional[str]=None
    treatment: Optional[str]=None
    prescription_details: Optional[str]=None
    attachment_url: Optional[str]=None
    cost_usd: Optional[float]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadMedicalRecords(BaseModel):
    pet_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    record_date: Optional[Any]=None
    record_type: Optional[str]=None
    diagnosis: Optional[str]=None
    treatment: Optional[str]=None
    prescription_details: Optional[str]=None
    attachment_url: Optional[str]=None
    cost_usd: Optional[float]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    user_id: Optional[int]=None
    pet_id: Optional[int]=None
    reminder_type: Optional[str]=None
    reminder_date: Optional[Any]=None
    title: Optional[str]=None
    description: Optional[str]=None
    recurrence_pattern: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadReminders(BaseModel):
    user_id: Optional[int]=None
    pet_id: Optional[int]=None
    reminder_type: Optional[str]=None
    reminder_date: Optional[Any]=None
    title: Optional[str]=None
    description: Optional[str]=None
    recurrence_pattern: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    pet_id: Optional[int]=None
    user_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    confirmation_code: Optional[str]=None
    notes: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadAppointments(BaseModel):
    pet_id: Optional[int]=None
    user_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    confirmation_code: Optional[str]=None
    notes: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vaccinations(BaseModel):
    pet_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    vaccine_name: Optional[str]=None
    administration_date: Optional[datetime.date]=None
    expiry_date: Optional[datetime.date]=None
    batch_number: Optional[str]=None
    notes: Optional[str]=None
    is_current: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadVaccinations(BaseModel):
    pet_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    vaccine_name: Optional[str]=None
    administration_date: Optional[datetime.date]=None
    expiry_date: Optional[datetime.date]=None
    batch_number: Optional[str]=None
    notes: Optional[str]=None
    is_current: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAppointments(BaseModel):
    pet_id: Optional[int]=None
    user_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    confirmation_code: Optional[str]=None
    notes: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReminders(BaseModel):
    user_id: Optional[int]=None
    pet_id: Optional[int]=None
    reminder_type: Optional[str]=None
    reminder_date: Optional[str]=None
    title: Optional[str]=None
    description: Optional[str]=None
    recurrence_pattern: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    pet_id: Optional[int]=None
    reminder_type: Optional[str]=None
    reminder_date: Optional[str]=None
    title: Optional[str]=None
    description: Optional[str]=None
    recurrence_pattern: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMedicalRecordsId(BaseModel):
    id: Optional[int]=None
    pet_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    record_date: Optional[str]=None
    record_type: Optional[str]=None
    diagnosis: Optional[str]=None
    treatment: Optional[str]=None
    prescription_details: Optional[str]=None
    attachment_url: Optional[str]=None
    cost_usd: Optional[Any]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMedicalRecords(BaseModel):
    pet_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    record_date: Optional[str]=None
    record_type: Optional[str]=None
    diagnosis: Optional[str]=None
    treatment: Optional[str]=None
    prescription_details: Optional[str]=None
    attachment_url: Optional[str]=None
    cost_usd: Optional[Any]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPets(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    species: Optional[str]=None
    breed: Optional[str]=None
    date_of_birth: Optional[Any]=None
    gender: Optional[str]=None
    weight_kg: Optional[Any]=None
    microchip_id: Optional[str]=None
    profile_picture_url: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVeterinarians(BaseModel):
    clinic_name: Optional[str]=None
    vet_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    notes: Optional[str]=None
    is_preferred: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVaccinations(BaseModel):
    pet_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    vaccine_name: Optional[str]=None
    administration_date: Optional[Any]=None
    expiry_date: Optional[Any]=None
    batch_number: Optional[str]=None
    notes: Optional[str]=None
    is_current: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVeterinariansId(BaseModel):
    id: Optional[int]=None
    clinic_name: Optional[str]=None
    vet_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    notes: Optional[str]=None
    is_preferred: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: Optional[int]=None
    pet_id: Optional[int]=None
    user_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    confirmation_code: Optional[str]=None
    notes: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVaccinationsId(BaseModel):
    id: Optional[int]=None
    pet_id: Optional[int]=None
    veterinarian_id: Optional[int]=None
    vaccine_name: Optional[str]=None
    administration_date: Optional[Any]=None
    expiry_date: Optional[Any]=None
    batch_number: Optional[str]=None
    notes: Optional[str]=None
    is_current: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPetsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    species: Optional[str]=None
    breed: Optional[str]=None
    date_of_birth: Optional[Any]=None
    gender: Optional[str]=None
    weight_kg: Optional[Any]=None
    microchip_id: Optional[str]=None
    profile_picture_url: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

