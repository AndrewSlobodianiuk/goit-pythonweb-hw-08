from sqlalchemy.ext.asyncio import AsyncSession

from src.database.models import Contact
from src.repositories.contact import ContactRepository
from src.schemas import ContactCreate, ContactUpdate


class ContactService:
    def __init__(self, session: AsyncSession):
        self.repository = ContactRepository(session)

    async def get_all_contacts(self, name: str | None = None, last_name: str | None = None, email: str | None = None) -> list[Contact]:
        return await self.repository.get_all(name=name, last_name=last_name, email=email)

    async def get_contact_by_id(self, contact_id: int) -> Contact | None:
        return await self.repository.get_by_id(contact_id)

    async def create_contact(self, contact_data: ContactCreate) -> Contact:
        contact_dict = contact_data.model_dump()
        return await self.repository.create(contact_dict)

    async def update_contact(self, contact_id: int, contact_data: ContactUpdate) -> Contact | None:
        contact_dict = contact_data.model_dump()
        return await self.repository.update(contact_id, contact_dict)

    async def delete_contact(self, contact_id: int) -> bool:
        return await self.repository.delete(contact_id)

    async def get_upcoming_birthdays(self, days: int = 7) -> list[Contact]:
        return await self.repository.get_upcoming_birthdays(days)
