from flask import Blueprint, current_app, jsonify, request

from .extensions import db
from .models import Task

VALID_STATUSES = {"todo", "in_progress", "done"}

api_bp = Blueprint("api", __name__)


@api_bp.get("/health")
def health_check():
    return jsonify({"status": "ok"}), 200


@api_bp.get("/api/tasks")
def list_tasks():
    status = request.args.get("status")

    query = Task.query.order_by(Task.created_at.desc())
    if status:
        if status not in VALID_STATUSES:
            return jsonify({"error": "Invalid status filter."}), 400
        query = query.filter_by(status=status)

    tasks = [task.to_dict() for task in query.all()]
    return jsonify(tasks), 200


@api_bp.post("/api/tasks")
def create_task():
    data = request.get_json(silent=True) or {}

    title = (data.get("title") or "").strip()
    description = data.get("description")
    status = (data.get("status") or "todo").strip()

    if not title:
        return jsonify({"error": "Title is required."}), 400

    if status not in VALID_STATUSES:
        return jsonify({"error": "Invalid status."}), 400

    task = Task(title=title, description=description, status=status)
    db.session.add(task)
    db.session.commit()

    current_app.logger.info("task_created", extra={"task_id": task.id, "status": task.status})
    return jsonify(task.to_dict()), 201


@api_bp.get("/api/tasks/<int:task_id>")
def get_task(task_id):
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "Task not found."}), 404

    return jsonify(task.to_dict()), 200


@api_bp.patch("/api/tasks/<int:task_id>")
def update_task(task_id):
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "Task not found."}), 404

    data = request.get_json(silent=True) or {}

    if "title" in data:
        title = (data.get("title") or "").strip()
        if not title:
            return jsonify({"error": "Title cannot be empty."}), 400
        task.title = title

    if "description" in data:
        task.description = data.get("description")

    if "status" in data:
        status = (data.get("status") or "").strip()
        if status not in VALID_STATUSES:
            return jsonify({"error": "Invalid status."}), 400
        task.status = status

    db.session.commit()

    current_app.logger.info("task_updated", extra={"task_id": task.id, "status": task.status})
    return jsonify(task.to_dict()), 200


@api_bp.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "Task not found."}), 404

    db.session.delete(task)
    db.session.commit()

    current_app.logger.info("task_deleted", extra={"task_id": task_id})
    return "", 204
