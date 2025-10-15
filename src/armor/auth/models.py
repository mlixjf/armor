from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

from armor.database import BaseModel


class User(BaseModel):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True, comments="主键")
    username: Mapped[str] = mapped_column(nullable=False, comments="用户名")
    password: Mapped[str] = mapped_column(nullable=False, comments="密码")
    email: Mapped[str] = mapped_column(nullable=False, unique=True, comments="邮箱")
    tasks: Mapped[List["Task"]] = relationship("Task", back_populates="user")


class Task(BaseModel):
    __tablename__ = "task"

    id: Mapped[int] = mapped_column(primary_key=True, comments="主键")
    title: Mapped[str] = mapped_column(nullable=False, comments="标题")
    description: Mapped[str] = mapped_column(nullable=True, comments="描述")
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), comments="用户ID")

    user: Mapped["User"] = relationship("User", back_populates="tasks")