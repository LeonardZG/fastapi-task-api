def test_create_and_get_task(client):
    res = client.post("/tasks", json={"title": "Test Task"})
    assert res.status_code == 200
    data = res.json()
    assert data["title"] == "Test Task"
    assert data["status"] == "open"
    task_id = data["id"]

    res = client.get(f"/tasks/{task_id}")
    assert res.status_code == 200
    data = res.json()
    assert data["id"] == task_id
    assert data["title"] == "Test Task"


def test_update_task_status(client):
    res = client.post("/tasks", json={"title": "Update Me"})
    task_id = res.json()["id"]

    res = client.put(f"/tasks/{task_id}", json={"status": "done"})
    assert res.status_code == 200
    assert res.json()["status"] == "done"


def test_delete_task(client):
    res = client.post("/tasks", json={"title": "Delete Me"})
    task_id = res.json()["id"]

    res = client.delete(f"/tasks/{task_id}")
    assert res.status_code == 200
    assert res.json()["deleted"] is True

    res = client.get(f"/tasks/{task_id}")
    assert res.status_code == 404


def test_invalid_status_rejected(client):
    res = client.post("/tasks", json={"title": "Invalid Status Test"})
    task_id = res.json()["id"]

    res = client.put(f"/tasks/{task_id}", json={"status": "invalid"})
    assert res.status_code == 422
