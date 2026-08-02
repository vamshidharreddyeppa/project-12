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

1. Create env file
cp .env.example .env

2. Put the real API key in .env
Do not commit .env

3. Test without spending money
python3 app.py --dry-run
python3 run_traffic.py --dry-run

4. Predict cost before live run
python3 token_cost.py --in 220 --out 120 --in-price 0.10 --out-price 0.40 --requests 100 | tee prediction-output.txt

5. Check FinOps alert script against sample bill
bash finops_alerts.sh --budget 5 --threshold 0.8 --tag-key project | tee finops-alert-output.txt

6. Run live traffic only after budget and alert are configured
python3 run_traffic.py

7. Check outputs
cat traffic-run.log
cat usage-summary.txt
cat billing-notes.txt

Total real spend:
Measured API usage cost for the live run was $0.004223 for 100 requests. The billing dashboard may round this very small amount to $0.00 or less than one cent.

Note:
Do not submit .env or __pycache__.
