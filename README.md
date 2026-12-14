# CS Specialization Advisor (CAMPUS MIND)

## 1. Project Overview
CS Specialization Advisor is an ontology-based recommendation system that helps Computer Science students identify a suitable specialization based on their interests.

The knowledge lives in an OWL ontology built in Protégé. The HermiT reasoner infers which recommendation class a student belongs to. A web application (CS Path) sends the student's choice to a Python backend, which runs HermiT and returns the inferred recommendation to the page.

## 2. Intended Users
Computer Science students who need guidance in choosing a specialization.

## 3. Questions the System Answers
- Which specialization should a student with a given interest be recommended?
- Which students in the ontology are recommended for a given specialization?

## 4. Supported Specializations
- Artificial Intelligence
- Data Science
- Cyber Security
- Software Engineering

## 5. Ontology Structure

### Main Classes
- Student
- Specialization
- Skill
- Interest (with subclasses such as AI, DataAnalysis, NetworkSecurity, SoftwareDevelopment)

### Student Recommendation Classes (defined classes)
- AIRecommendedStudent
- DataScienceRecommendedStudent
- CyberSecurityRecommendedStudent
- SoftwareEngineeringRecommendedStudent

### Object Properties
- hasSkill
- hasInterest
- recommendedSpecialization

### Data Properties
- studentName
- skillLevel
- interestLevel

## 6. Reasoning Rules
Each recommendation class is an equivalent class (defined class) with a restriction on `hasInterest`. The reasoner classifies a student into the class whose restriction they satisfy.

| Student has interest in | Inferred class |
|---|---|
| AI | AIRecommendedStudent |
| DataAnalysis | DataScienceRecommendedStudent |
| NetworkSecurity | CyberSecurityRecommendedStudent |
| SoftwareDevelopment | SoftwareEngineeringRecommendedStudent |

## 7. Sample Data
**Student1**
- Name: Ahmed
- Skill Level: Intermediate
- Interest Level: 5
- Skill: Programming
- Current Interest: AI

## 8. Queries
All queries are DL Queries (query type: Instances), run with HermiT. Details are in `Queries.txt`.

| # | Query | What it answers |
|---|---|---|
| 1 | `AIRecommendedStudent and Student` | Students recommended for AI |
| 2 | `DataScienceRecommendedStudent and Student` | Students recommended for Data Science |
| 3 | `CyberSecurityRecommendedStudent and Student` | Students recommended for Cyber Security |
| 4 | `SoftwareEngineeringRecommendedStudent and Student` | Students recommended for Software Engineering |

## 9. How to Run in Protégé
1. Open Protégé.
2. Open `CS_Specialization_Advisor_Final.owl`.
3. Select the HermiT reasoner (Reasoner menu).
4. Choose Reasoner > Start reasoner.
5. Check that no inconsistency or unsatisfiable class is reported (this is the consistency check).
6. Open the DL Query tab, select Instances, and run the queries above.

## 10. Test Cases (Protégé)

| # | Input fact | Expected result | Actual result |
|---|---|---|---|
| P1 | Student1 hasInterest DataAnalysis | Student1 is a DataScienceRecommendedStudent | Student1 inferred under DataScienceRecommendedStudent |
| P2 | Change Student1 hasInterest to AI, rerun the reasoner | Student1 is an AIRecommendedStudent and no longer a DataScienceRecommendedStudent | Query 1 returns Student1; Query 2 returns no result |

P1 and P2 together show the required case where changing one input fact changes what the reasoner infers.

## 11. Integrated Application (Creativity Bonus)

### Idea
The "Quick Track Matcher" in the CS Path website asks the student questions. When the final choice maps to a supported specialization, the website asks the Python backend, which runs HermiT on the ontology. The recommendation shown to the student is the class inferred by the reasoner, and the page displays the note "Inferred by HermiT Reasoner from the Protégé ontology".

### Architecture
`index.html` (frontend) -> `app.py` (Flask) -> Owlready2 -> HermiT -> ontology (`.owl`) -> result -> `index.html`

### Backend endpoints
| Endpoint | Purpose |
|---|---|
| `/` | Health check |
| `/test` | Confirms Flask is connected |
| `/ontology` | Lists the classes loaded from the OWL file |
| `/recommend?interest=<name>` | Creates a temporary student with the given interest, runs HermiT and returns the inferred recommendation classes |

Supported `interest` values and the ontology interest class each one uses:

| interest value | Ontology interest class |
|---|---|
| AI | AI |
| DataScience | DataAnalysis |
| CyberSecurity | NetworkSecurity |
| SoftwareEngineering | SoftwareDevelopment |

Each request loads a fresh, isolated copy of the ontology, so earlier requests never affect later results. The OWL file itself is never modified.

### Mapping in the website
| Website track | Interest sent to backend |
|---|---|
| Artificial Intelligence | AI |
| Data Science | DataScience |
| Cybersecurity | CyberSecurity |
| Web Development | SoftwareEngineering |

### Setup
Requirements:
- Python 3
- Java (needed by HermiT)
- Python packages: `flask`, `owlready2`, `flask-cors`

Install:
```
py -m pip install flask owlready2 flask-cors
```

Run:
1. Put `app.py`, `index.html` and `CS_Specialization_Advisor_Final.owl` in the same folder.
2. In a terminal inside that folder run: `py app.py`
3. Wait for `Running on http://127.0.0.1:5000`.
4. Open `index.html` in the browser and use the Quick Track Matcher.

### Test Cases (Application)

| # | Input (student choice) | Request sent | Expected result | Actual result |
|---|---|---|---|---|
| A1 | AI & Deep Learning | `interest=AI` | AIRecommendedStudent | AIRecommendedStudent. Page shows "Best match: Artificial Intelligence" with the HermiT note |
| A2 | Data Science & BI | `interest=DataScience` | DataScienceRecommendedStudent | DataScienceRecommendedStudent only |
| A3 | Cybersecurity | `interest=CyberSecurity` | CyberSecurityRecommendedStudent | CyberSecurityRecommendedStudent only |
| A4 | Websites (Web Dev) | `interest=SoftwareEngineering` | SoftwareEngineeringRecommendedStudent | SoftwareEngineeringRecommendedStudent. Page shows "Best match: Web Development" |
| A5 | Change the choice from A2 (Data Science) to A1 (AI) | `interest=DataScience`, then `interest=AI` | The recommendation changes from Data Science to AI | Result changed from DataScienceRecommendedStudent to AIRecommendedStudent |
| A6 | Phone Apps (Mobile) | none | Track is selected without the reasoner | Page shows the match without the HermiT note |
| A7 | Any supported choice with the server stopped | request fails | Page still works using the local result | Page shows the match without an error message and without the HermiT note |

## 12. Limitations
- The ontology covers 4 specializations. Mobile, Cloud/Networks, Game Development and Embedded/IoT tracks are still selected by JavaScript in the website, not by the reasoner.
- The Web Development track is linked to the Software Engineering class in the ontology.
- The backend must be running for the reasoner-based recommendations. Without it, the site falls back to the local result.

## 13. Project Files
- `CS_Specialization_Advisor_Final.owl`: the ontology
- `app.py`: Flask backend that runs HermiT through Owlready2
- `index.html`: the CS Path website
- `Queries.txt`: DL queries
- `README.md`: this file

## 14. Team
| Name | Student ID |
|---|---|
| (shahd moustafa - farid hany ) | (24030293-24030129) |

## 15. Conclusion
The project shows how an OWL ontology and the HermiT reasoner can classify students according to their interests, and how that inferred result can drive a visible step in a working application.
