
# GitHub Actions + OIDC + AWS S3 Example

This project demonstrates how to use GitHub Actions with OIDC to securely create an AWS S3 bucket, upload a sample file, and retrieve it without storing AWS credentials.

## 🔧 How It Works

- Uses the `aws-actions/configure-aws-credentials@v2` action to authenticate via OIDC.
- Creates an S3 bucket named uniquely per workflow run.
- Uploads `sample-data.txt` from the `data/` folder to the S3 bucket.
- Retrieves the file and outputs its content.

## ⚡ Prerequisites

1. Configure IAM Role in AWS with trust relationship for OIDC and appropriate permissions (S3 access).
2. Update `.github/workflows/deploy-s3.yml` with your:
    - `<YOUR_AWS_ACCOUNT_ID>`
    - `<YOUR_OIDC_ROLE_NAME>`

## 🚀 Usage

Push code to the `main` branch and the workflow will automatically run.
