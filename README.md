S3 Tiering Monitor — AWS Lambda

This project scans an S3 bucket and logs the storage class of each object. It's designed to help monitor tiering status and support lifecycle transitions (e.g., STANDARD to GLACIER). Built with AWS Lambda and deployed via Terraform.

What It Does

- Connects to a specified S3 bucket  
- Lists all objects and logs their storage class  
- Emits logs to CloudWatch for easy monitoring  
- Can be scheduled weekly using EventBridge  

Setup Instructions

1. Clone the Repo

`bash
git clone https://github.com/your-username/s3-tiering-monitor.git
cd s3-tiering-monitor
`

2. Update Bucket Name

Edit lambda_function.py and replace:

`python
bucket = 'kat2-bucket-test'
`

with your target bucket name.

3. Deploy with Terraform

`bash
cd infra
terraform init
terraform apply
`

This creates:
- IAM role with CloudWatch + S3 access  
- Lambda function  
- Scheduled trigger (disabled by default)  

Manual Testing

Zip and deploy the function:

`bash
zip tieringmonitor.zip lambdafunction.py

aws lambda update-function-code \
  --function-name tiering_monitor \
  --zip-file fileb://tiering_monitor.zip \
  --region eu-west-2
`

Invoke manually:

`bash
aws lambda invoke \
  --function-name tiering_monitor \
  --payload '{}' \
  --region eu-west-2 \
  output.json
`

Sample CloudWatch Logs

`
✅ Lambda started — beginning S3 scan.
2025-11-01T03:30:24.365Z
📦 Object: file11.txt | Storage Class: STANDARD
📦 Object: file2.txt | Storage Class: STANDARD
📦 Object: file3.txt | Storage Class: STANDARD
✅ Scan complete.
`

Cost-Saving Tips

Disable the schedule when not in use:

`bash
aws events disable-rule \
  --name tieringmonitorschedule \
  --region eu-west-2
`

Re-enable when ready:

`bash
aws events enable-rule \
  --name tieringmonitorschedule \
  --region eu-west-2
`

Repo Structure

`
s3-tiering-monitor/
├── src/
│   └── lambda_function.py
├── infra/
│   └── main.tf
├── README.md
`

Future Enhancements

- Skip already-tiered objects  
- Add object age/size filters  
- Push metrics to CloudWatch  
- Trigger lifecycle transitions  

---

Built by Tammy Kalio
