
from flask import Flask, render_template, request, redirect, url_for

from add import add_task
from view import view_tasks
from search import search_task, complete_task
from delete_task import delete_task
import task_store

app = Flask(__name__)


@app.route("/")
def home():
    return render_template(
        "index.html",
        tasks=view_tasks(),
        completed_tasks=task_store.completed_tasks,
        searched_task=None,
        message=None
    )


@app.route("/add", methods=["POST"])
def add():
    name = request.form.get("task_name", "")
    description = request.form.get("task_description", "")

    if add_task(name, description):
        message = "Task added successfully!"
    else:
        message = "Please enter a valid task name."

    return render_template(
        "index.html",
        tasks=view_tasks(),
        completed_tasks=task_store.completed_tasks,
        searched_task=None,
        message=message
    )


@app.route("/search", methods=["POST"])
def search():
    try:
        task_id = int(request.form.get("task_id", ""))
        result = search_task(task_id)
    except ValueError:
        result = None

    return render_template(
        "index.html",
        tasks=view_tasks(),
        completed_tasks=task_store.completed_tasks,
        searched_task=result,
        message="Task found!" if result else "Task not found!"
    )


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete(task_id):
    complete_task(task_id)
    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    delete_task(task_id)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
