# GitHub Actions + AWS OIDC + S3 Automation Example

This project demonstrates how to use **GitHub Actions** with **OIDC authentication** to securely interact with AWS services, specifically to create an S3 bucket, upload sample data, and retrieve it – all without storing AWS credentials.

---

## 🚀 Project Overview

With modern cloud automation workflows, security and best practices are critical.  
This project shows how to implement a secure CI/CD pipeline using GitHub Actions and AWS OIDC to:

1. Authenticate securely using OpenID Connect (OIDC).
2. Create an S3 bucket in the least expensive configuration.
3. Upload a sample file to the S3 bucket.
4. Retrieve the file and output its content in workflow logs.

---

## ✅ Why Use OIDC?

🔒 No need to store long-lived AWS Access Keys or Secrets in GitHub.  
🔑 Uses short-lived, on-demand credentials from GitHub’s OIDC provider.  
🌐 IAM Role assumes permissions only for the specific repo and branch.

---

## ⚡ Prerequisites

Before using this project, make sure to:

1. Set up an **OIDC identity provider** in AWS:
   - URL: `https://token.actions.githubusercontent.com`
   - Audience: `sts.amazonaws.com`

2. Create an **IAM Role** in AWS with:
   - Create an IAM Role with web identity, add Github username, repo and branch.
   - Inline policy granting these permissions:
     ```json
     {
       "Version": "2012-10-17",
       "Statement": [
         {
           "Effect": "Allow",
           "Action": [
             "s3:CreateBucket",
             "s3:PutObject",
             "s3:GetObject",
             "s3:ListBucket"
           ],
           "Resource": "*"
         }
       ]
     }
     ```

3. Update the workflow `.github/workflows/deploy-s3.yml` with your:
   - AWS Account ID
   - IAM Role ARN

---


## 🏗️ Repository Structure

- `.github/`
  - `workflows/`
    - `deploy-s3.yml` &nbsp;&nbsp;# GitHub Actions workflow
- `data/`
  - `sample-data.txt` &nbsp;&nbsp;# Sample file to upload to S3
- `README.md` &nbsp;&nbsp;# This file



---

## ⚡ How It Works

1. On every push to the `main` branch, the GitHub Actions workflow is triggered.
2. The workflow authenticates to AWS using OIDC.
3. An S3 bucket with a unique name is created.
4. A sample data file is uploaded to the bucket.
5. The file is retrieved and output in the logs to verify success.

---


