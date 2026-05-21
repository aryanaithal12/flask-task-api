def test_create_task(client):
    response = client.post(
        "/api/tasks",
        json={
            "title": "Write docs",
            "description": "README for portfolio project",
            "status": "todo",
        },
    )

    data = response.get_json()
    assert response.status_code == 201
    assert data["title"] == "Write docs"
    assert data["status"] == "todo"


def test_create_task_requires_title(client):
    response = client.post("/api/tasks", json={"description": "Missing title"})

    assert response.status_code == 400
    assert response.get_json()["error"] == "Title is required."


def test_list_tasks(client):
    client.post("/api/tasks", json={"title": "Task A"})
    client.post("/api/tasks", json={"title": "Task B", "status": "in_progress"})

    response = client.get("/api/tasks")

    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_filter_tasks_by_status(client):
    client.post("/api/tasks", json={"title": "Task A", "status": "todo"})
    client.post("/api/tasks", json={"title": "Task B", "status": "done"})

    response = client.get("/api/tasks?status=done")
    tasks = response.get_json()

    assert response.status_code == 200
    assert len(tasks) == 1
    assert tasks[0]["status"] == "done"


def test_update_task(client):
    created = client.post("/api/tasks", json={"title": "Old title"}).get_json()

    response = client.patch(
        f"/api/tasks/{created['id']}",
        json={"title": "New title", "status": "done"},
    )

    assert response.status_code == 200
    assert response.get_json()["title"] == "New title"
    assert response.get_json()["status"] == "done"


def test_delete_task(client):
    created = client.post("/api/tasks", json={"title": "Delete me"}).get_json()

    delete_response = client.delete(f"/api/tasks/{created['id']}")
    fetch_response = client.get(f"/api/tasks/{created['id']}")

    assert delete_response.status_code == 204
    assert fetch_response.status_code == 404
