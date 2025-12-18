from flask import Flask, render_template, request, redirect, flash
from datetime import datetime
from models import db, Event, Resource, EventResourceAllocation

app = Flask(__name__)
app.secret_key = "secret123"

import os
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(BASE_DIR, "database.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def events():
    all_events = Event.query.all()
    return render_template("events.html", events=all_events)

@app.route("/add_event", methods=["GET", "POST"])
def add_event():
    if request.method == "POST":
        start_time = datetime.fromisoformat(request.form["start"])
        end_time = datetime.fromisoformat(request.form["end"])

        if start_time >= end_time:
            flash("Start time must be before end time")
            return redirect("/add_event")

        event = Event(
            title=request.form["title"],
            start_time=start_time,
            end_time=end_time,
            description=request.form["description"]
        )

        db.session.add(event)
        db.session.commit()

        return redirect("/")

    return render_template("add_event.html")

@app.route("/resources")
def resources():
    all_resources = Resource.query.all()
    return render_template("resources.html", resources=all_resources)

@app.route("/add_resource", methods=["GET", "POST"])
def add_resource():
    if request.method == "POST":
        resource = Resource(
            name=request.form["name"],
            type=request.form["type"]
        )

        db.session.add(resource)
        db.session.commit()

        return redirect("/resources")

    return render_template("add_resource.html")

@app.route("/allocate", methods=["GET", "POST"])
def allocate():
    all_events = Event.query.all()
    all_resources = Resource.query.all()

    if request.method == "POST":
        event_id = int(request.form["event_id"])
        resource_id = int(request.form["resource_id"])

        selected_event = Event.query.get(event_id)

        conflict = db.session.query(Event).join(
            EventResourceAllocation
        ).filter(
            EventResourceAllocation.resource_id == resource_id,
            Event.start_time < selected_event.end_time,
            Event.end_time > selected_event.start_time
        ).first()

        if conflict:
            flash("Resource already booked for this time period")
            return redirect("/allocate")

        allocation = EventResourceAllocation(
            event_id=event_id,
            resource_id=resource_id
        )

        db.session.add(allocation)
        db.session.commit()

        flash("Resource allocated successfully")
        return redirect("/allocate")

    return render_template(
        "allocate.html",
        events=all_events,
        resources=all_resources
    )

@app.route("/report")
def report():
    report_data = []
    all_resources = Resource.query.all()

    for resource in all_resources:
        allocated_events = db.session.query(Event).join(
            EventResourceAllocation
        ).filter(
            EventResourceAllocation.resource_id == resource.id
        ).all()

        total_hours = 0
        for event in allocated_events:
            duration = event.end_time - event.start_time
            total_hours += duration.seconds / 3600

        report_data.append({
            "resource": resource.name,
            "hours": round(total_hours, 2),
            "upcoming": len(allocated_events)
        })

    return render_template("report.html", data=report_data)

if __name__ == "__main__":
    app.run(debug=True)
