from fastapi import APIRouter, Depends, HTTPException, status

from app.application.schemas.category import CategoryCreate, CategoryRead
from app.application.services.categories import CategoryService
from app.presentation.dependencies import get_category_service


router = APIRouter(prefix="/categories", tags=["categories"])


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_category_route(
    category_data: CategoryCreate, category_service: CategoryService = Depends(get_category_service)
) -> CategoryRead:
    """Создать новую категорию."""
    try:
        new_category_domain = await category_service.create_category(category_data)
        return CategoryRead.model_validate(new_category_domain)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e)) from None
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"An unexpected error occurred: {e}"
        ) from None


@router.get("/{category_id}")
async def get_category_by_id_route(
    category_id: int, category_service: CategoryService = Depends(get_category_service)
) -> CategoryRead:
    """Получить категорию по ID."""
    category_domain = await category_service.get_category_by_id(category_id)
    if not category_domain:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return CategoryRead.model_validate(category_domain)


@router.get("/")
async def get_all_categories_route(
    skip: int = 0, limit: int = 100, category_service: CategoryService = Depends(get_category_service)
) -> list[CategoryRead]:
    """Получить список всех категорий."""
    categories_domain = await category_service.get_all_category(skip=skip, limit=limit)
    return [CategoryRead.model_validate(category) for category in categories_domain]
