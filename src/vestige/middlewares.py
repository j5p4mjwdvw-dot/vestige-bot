python
"""Dependency injection for handlers."""

from __future__ import annotations

import os
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject

from .config import Settings
from .storage import Storage

class DependenciesMiddleware(BaseMiddleware):
    def __init__(self, storage: Storage, settings: Settings) -> None:
        self._storage = storage
        self._settings = settings

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        allowed = os.getenv("ALLOWED_USER_IDS", "")
        if allowed and isinstance(event, Message) and not event.business_connection_id:
            if event.from_user and str(event.from_user.id) not in allowed.split(","):
                return None
        data["storage"] = self._storage
        data["settings"] = self._settings
        return await handler(event, data)

        
