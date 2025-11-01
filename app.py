from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample data, in real-world applications, this can be saved in a database.
tasks = []  # List to store tasks and costs
salary = 0  # Default salary value

@app.route("/", methods=["GET", "POST"])
def index():
    global salary, tasks
    total_cost = sum([task["task_cost"] for task in tasks])  # Calculate total cost of tasks
    remaining_budget = salary - total_cost  # Calculate remaining budget
    
    if request.method == "POST":
        # Handle the Restart button click
        if request.form.get("restart") == "true":
            tasks = []  # Reset tasks
            salary = 0  # Reset salary
            return redirect(url_for("index"))  # Redirect to reload page with empty data
        
        # Add a new task with its cost
        task_name = request.form.get("task_name")
        task_cost_input = request.form.get("task_cost")
        
        if task_cost_input:
            try:
                task_cost = float(task_cost_input)
                tasks.append({"task_name": task_name, "task_cost": task_cost})
            except ValueError:
                pass  # Ignore invalid task cost (don't add the task)

        # Update salary if a new salary is set
        salary_input = request.form.get("salary")
        if salary_input:  # Only update salary if it's provided
            salary = float(salary_input)

        return redirect(url_for("index"))

    return render_template("index.html", tasks=tasks, salary=salary, total_cost=total_cost, remaining_budget=remaining_budget)

if __name__ == "__main__":
    app.run(debug=True,port=3000)
