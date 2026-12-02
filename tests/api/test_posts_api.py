import pytest

pytestmark = pytest.mark.api

CAMPOS_POST = {"userId", "id", "title", "body"}


def test_get_post_existente(api_client):
    response = api_client.get("/posts/1")

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")

    post = response.json()
    assert set(post.keys()) == CAMPOS_POST
    assert post["id"] == 1
    assert isinstance(post["userId"], int)
    assert isinstance(post["title"], str) and post["title"]


def test_get_posts_filtrados_por_usuario(api_client):
    response = api_client.get("/posts", params={"userId": 1})

    assert response.status_code == 200
    posts = response.json()
    assert len(posts) == 10
    assert all(post["userId"] == 1 for post in posts)


def test_get_post_inexistente_devuelve_404(api_client):
    response = api_client.get("/posts/9999")

    assert response.status_code == 404
    assert response.json() == {}


def test_crear_post(api_client):
    payload = {
        "title": "Post de prueba QA",
        "body": "Contenido generado por el framework de automatización",
        "userId": 1,
    }

    response = api_client.post("/posts", payload)

    assert response.status_code == 201
    creado = response.json()
    assert creado["title"] == payload["title"]
    assert creado["body"] == payload["body"]
    assert creado["userId"] == payload["userId"]
    assert creado["id"] > 100  # la API le asigna un id nuevo


def test_eliminar_post(api_client):
    response = api_client.delete("/posts/1")

    assert response.status_code == 200
    assert response.json() == {}


def test_flujo_encadenado(api_client):
    # 1) GET: obtener un post existente y quedarnos con su userId
    post = api_client.get("/posts/1")
    assert post.status_code == 200
    user_id = post.json()["userId"]

    # 2) GET: pedir al autor usando el userId del paso anterior
    user = api_client.get(f"/users/{user_id}")
    assert user.status_code == 200
    assert user.json()["id"] == user_id

    # 3) POST: crear un post a nombre de ese autor
    payload = {
        "title": f"Respuesta para {user.json()['name']}",
        "body": "Post creado en un flujo encadenado",
        "userId": user_id,
    }
    creado = api_client.post("/posts", payload)
    assert creado.status_code == 201
    assert creado.json()["userId"] == user_id