from fastapi import APIRouter, Depends, HTTPException, status

from app.application.schemas.post import PostCreate, PostRead
from app.application.services.categories import CategoryService
from app.application.services.posts import PostService
from app.presentation.dependencies import get_category_service, get_post_service


router = APIRouter(prefix="/posts", tags=["Posts"])


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_post_route(post_data: PostCreate, post_service: PostService = Depends(get_post_service)) -> PostRead:
    """Создать новый пост."""
    try:
        new_post_domain = await post_service.create_post(post_data)
        return PostRead.model_validate(new_post_domain)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)) from None
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"An unexpected error occurred: {e}"
        ) from None


@router.get("/{post_id}")
async def get_post_post_by_id_route(post_id: int, post_service: PostService = Depends(get_post_service)) -> PostRead:
    """Получить пост по ID."""
    post_domain = await post_service.get_post_by_id(post_id)
    if not post_domain:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return PostRead.model_validate(post_domain)


@router.get("/")
async def get_all_posts_route(
    skip: int = 0, limit: int = 100, post_service: PostService = Depends(get_post_service)
) -> list[PostRead]:
    """Получить список всех постов."""
    post_domain = await post_service.get_all_posts(skip=skip, limit=limit)
    return [PostRead.model_validate(post) for post in post_domain]


@router.get("/category/{category_id}")
async def get_posts_by_category_route(
    category_id: int,
    skip: int = 0,
    limit: int = 100,
    post_service: PostService = Depends(get_post_service),
    category_service: CategoryService = Depends(get_category_service),
) -> list[PostRead]:
    category = await category_service.get_category_by_id(category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    posts = await post_service.get_posts_by_category_id(category_id=category_id, skip=skip, limit=limit)
    return [PostRead.model_validate(post) for post in posts]
