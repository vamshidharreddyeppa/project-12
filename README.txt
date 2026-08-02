Project 12 - Deploy in the Cloud, Read the Bill
Normal Tier
Vamshidhar Reddy Eppa

This project runs a small donor thank-you letter assistant with synthetic donor data only.
No real donor information is used.

Files:
deploy-notes.txt
finops_alerts.sh
sample-bill.csv
token_cost.py
app.py
run_traffic.py
synthetic_donors.csv
.env.example
cost-prediction.txt
prediction-output.txt
finops-alert-output.txt
traffic-run.log
usage-summary.txt
billing-notes.txt
COST_REPORT.docx
agent-log.txt
README.txt
.gitignore

How to run:

1. Copy env file
cp .env.example .env

2. Add API key in .env

3. Run test mode
python3 app.py --dry-run
python3 run_traffic.py --dry-run

4. Predict cost before live run
python3 token_cost.py --in 220 --out 120 --in-price 0.10 --out-price 0.40 --requests 100

5. Run real traffic
python3 run_traffic.py

6. Check output files
cat traffic-run.log
cat usage-summary.txt
cat billing-notes.txt

Total real spend:
Measured API usage cost for the live run was $0.004223 for 100 requests. The billing dashboard may round this very small amount to $0.00 or less than one cent.

