

AI Governance Scorecard

A lightweight AI governance diagnostic and maturity assessment tool designed to evaluate how prepared an organization is to responsibly deploy, manage, and monitor AI systems.

The tool can operate in two modes:
	•	Interactive governance assessment through structured governance questions
	•	Automated database evaluator that inspects metadata and structural signals from a data environment

Together these capabilities provide a rapid diagnostic of AI governance readiness and highlight areas where governance controls should be strengthened.

⸻

Overview

Organizations are deploying AI systems faster than governance structures can evolve. Many teams lack visibility into:
	•	how AI systems are governed
	•	whether sensitive data is appropriately controlled
	•	whether monitoring and risk controls exist

The AI Governance Scorecard helps identify governance gaps by combining:
	•	governance questionnaire scoring
	•	automated metadata analysis
	•	governance maturity modeling

The result is a structured governance assessment that produces:
	•	overall AI governance maturity score
	•	domain-level governance insights
	•	prioritized governance recommendations

⸻

Key Features

Governance Assessment

The tool provides a structured evaluation across core AI governance domains.

Capabilities include:
	•	interactive governance questionnaire
	•	weighted maturity scoring
	•	domain-level governance insights
	•	prioritized remediation recommendations

⸻

Automated Database Evaluator

The platform can simulate connecting to a data environment and automatically analyze metadata signals that suggest governance maturity or risk.

The evaluator inspects elements such as:
	•	database schemas
	•	table structures
	•	column naming patterns
	•	potential sensitive data fields
	•	presence of audit columns
	•	metadata completeness

These signals are used to infer governance maturity across key domains.

This provides a technical governance diagnostic rather than relying exclusively on manual interviews.

⸻

Governance Scoring Engine

The scoring engine combines questionnaire responses and automated evaluator signals to produce:
	•	domain-level maturity scores
	•	overall governance maturity rating
	•	governance improvement recommendations

This approach allows governance assessments to scale while remaining explainable.

⸻

Project Structure

ai-governance-scorecard
│
├── main.py
│   Streamlit application entry point
│
├── engine
│   ├── __init__.py
│   ├── scoring.py
│   Governance scoring logic
│   ├── evaluator.py
│   Database metadata evaluation logic
│   └── connectors.py
│   Database connection layer
│
├── data
│   ├── questions.json
│   Governance assessment questions
│   └── sample.db
│   Sample database for demonstration
│
├── tests
│   Unit tests for scoring and evaluation
│
├── pyproject.toml
│   Python project configuration
│
└── README.md


⸻

Installation

This project uses uv for dependency and environment management.

Install uv:

pip install uv

Clone the repository:

git clone https://gitlab.com/redskull23/ai-governance-scorecard.git
cd ai-governance-scorecard

Install dependencies:

uv sync


⸻

Running the Application

Start the Streamlit application:

uv run streamlit run main.py

Open the application in your browser:

http://localhost:8501


⸻

Example Output

Example governance assessment:

Overall Governance Maturity

3.2 / 5

Key Findings
	•	sensitive data fields detected without classification
	•	missing audit columns in several tables
	•	monitoring signals inconsistent

Recommended Actions
	•	implement AI risk classification framework
	•	strengthen model monitoring controls
	•	establish formal AI governance policy

⸻

Methodology Behind the Tool

The AI Governance Scorecard is based on widely accepted principles used across responsible AI governance frameworks.

The tool evaluates governance maturity across several domains.

⸻

Governance Domains

Policy and Oversight

Evaluates the presence of formal governance policies, executive accountability structures, and oversight processes for AI systems.

Signals include:
	•	existence of governance frameworks
	•	defined roles and responsibilities
	•	oversight committees or governance boards

⸻

Risk Management

Evaluates whether organizations systematically identify and manage AI-related risks before deployment.

Signals include:
	•	AI risk classification frameworks
	•	model approval processes
	•	risk review mechanisms

⸻

Monitoring and Lifecycle Management

Evaluates whether AI systems are continuously monitored after deployment.

Signals include:
	•	monitoring pipelines
	•	model versioning
	•	lifecycle governance processes
	•	performance monitoring

⸻

Data Governance

Evaluates the governance of data used to train and operate AI systems.

Signals include:
	•	presence of sensitive data patterns
	•	metadata completeness
	•	audit columns
	•	data classification signals

⸻

Scoring Model

Each governance control is scored on a scale from 0 to 5.

Score	Meaning
0	No governance controls exist
1	Ad-hoc governance practices
2	Basic but inconsistent processes
3	Defined governance processes
4	Mature governance practices
5	Highly mature and monitored governance

Domain scores are calculated as weighted averages of the underlying governance controls.

Overall governance maturity is calculated as the average across all governance domains.

⸻

Maturity Interpretation

Score Range	Governance Maturity
0 – 2	High governance risk
2 – 3.5	Developing governance capability
3.5 – 4.5	Mature governance program
4.5 – 5	Advanced governance maturity


⸻

Automated Governance Signals

The database evaluator detects governance signals such as:
	•	potential sensitive data columns
	•	absence of audit fields
	•	missing metadata descriptions
	•	inconsistent schema design
	•	potential governance risk indicators

These signals are translated into governance scores using heuristic rules.

This approach accelerates governance discovery while remaining transparent.

⸻

Alignment With Governance Frameworks

The methodology aligns with principles from major AI governance frameworks including:
	•	NIST AI Risk Management Framework
	•	ISO 42001 AI Management Systems
	•	EU AI Act risk classification
	•	Responsible AI governance practices

Future versions will map controls directly to these frameworks.

⸻

Future Enhancements

Planned enhancements include:

Framework alignment
	•	NIST AI RMF control mapping
	•	ISO 42001 compliance scoring
	•	EU AI Act risk classification

Visualization
	•	governance maturity radar charts
	•	domain heatmaps
	•	executive dashboards

Reporting
	•	downloadable governance reports
	•	remediation roadmaps
	•	benchmarking

Advanced capabilities
	•	automated AI system risk classification
	•	model lifecycle governance tracking
	•	enterprise metadata integration

⸻

Use Cases

AI Governance Consulting

Rapidly evaluate governance maturity across organizations adopting AI.

Enterprise AI Risk Assessments

Identify governance gaps before scaling AI deployments.

Responsible AI Program Development

Support the design and implementation of enterprise AI governance frameworks.

⸻

Author

Andrew Pepper

Senior Technical Product Manager specializing in:
	•	AI governance
	•	data governance
	•	AI risk management
	•	enterprise AI platforms

GitLab
https://gitlab.com/redskull23

LinkedIn
https://www.linkedin.com/in/andrewpepper1

⸻

License

MIT License

⸻
