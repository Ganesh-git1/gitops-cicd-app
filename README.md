# GitOps CI/CD App

Small Flask app for learning an end-to-end GitOps CI/CD platform.

Flow: GitHub Actions -> SonarQube -> Docker -> Trivy -> Amazon ECR -> GitOps repo -> ArgoCD -> Amazon EKS.

Terraform code is kept in a separate repository: terraform-aws-infra.
Kubernetes files are kept in a separate repository: gitops-config.

## Run locally

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 and http://127.0.0.1:5000/health
