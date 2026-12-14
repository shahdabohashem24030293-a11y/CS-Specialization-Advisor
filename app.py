
from flask import Flask, jsonify, request
from flask_cors import CORS
from owlready2 import *

app = Flask(__name__)
CORS(app)

ONTOLOGY_FILE = "CS_Specialization_Advisor_Final.owl"


@app.route("/")
def home():
    return "CAMPUS MIND Backend is running!"


@app.route("/test")
def test():
    return jsonify({
        "status": "success",
        "message": "Python and Flask are connected!"
    })


@app.route("/ontology")
def ontology_test():
    try:
        world = World()
        onto = world.get_ontology(ONTOLOGY_FILE).load()

        classes = [cls.name for cls in onto.classes()]

        world.close()

        return jsonify({
            "status": "success",
            "classes": classes
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })


@app.route("/recommend")
def recommend():
    interest_name = request.args.get("interest", "AI")

    supported_interests = {
        "AI": "AI",
        "DataScience": "DataAnalysis",
        "CyberSecurity": "NetworkSecurity",
        "SoftwareEngineering": "SoftwareDevelopment"
    }

    if interest_name not in supported_interests:
        return jsonify({
            "status": "error",
            "message": "Unsupported interest"
        }), 400

    world = World()

    try:
        onto = world.get_ontology(ONTOLOGY_FILE).load()

        with onto:
            student = onto.Student("TemporaryStudent")

            interest_class = onto[supported_interests[interest_name]]

            if interest_class is None:
                raise ValueError("Interest class not found")

            interest = interest_class("TemporaryInterest")
            student.hasInterest = [interest]

        sync_reasoner([onto])

        recommendation_classes = [
            "AIRecommendedStudent",
            "DataScienceRecommendedStudent",
            "CyberSecurityRecommendedStudent",
            "SoftwareEngineeringRecommendedStudent"
        ]

        inferred = []

        for class_name in recommendation_classes:
            recommendation_class = onto[class_name]

            if recommendation_class in student.is_a:
                inferred.append(class_name)

        result = {
            "status": "success",
            "student": "TemporaryStudent",
            "interest": interest_name,
            "inferred_recommendations": inferred
        }

        world.close()
        return jsonify(result)

    except Exception as e:
        world.close()
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
