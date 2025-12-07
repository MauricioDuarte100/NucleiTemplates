# Nuclei Templates Collection

This repository contains a collection of custom and community-sourced templates for the [Nuclei](https://github.com/projectdiscovery/nuclei) vulnerability scanner. These templates are categorized by the type of vulnerability they are designed to detect.

## Repository Structure

The templates are organized into directories based on the vulnerability category. This structure allows for easy navigation and targeted scanning.

- **/auth-bypass/**: Templates for authentication bypass vulnerabilities.
- **/cve/**: Templates for specific CVEs (Common Vulnerabilities and Exposures).
- **/credentials/**: Templates for detecting hardcoded or default credentials.
- **/directory-traversal/**: Templates for directory traversal vulnerabilities.
- **/idor/**: Templates for Insecure Direct Object References.
- **/info-leak/**: Templates for information leakage.
- **/lfi/**: Templates for Local File Inclusion.
- **/misconfiguration/**: Templates for security misconfigurations.
- **/open-redirect/**: Templates for open redirect vulnerabilities.
- **/rce/**: Templates for Remote Code Execution.
- **/sqli/**: Templates for SQL Injection.
- **/ssrf/**: Templates for Server-Side Request Forgery.
- **/ssti/**: Templates for Server-Side Template Injection.
- **/takeover/**: Templates for subdomain and other takeover vulnerabilities.
- **/xss/**: Templates for Cross-Site Scripting.
- **/xxe/**: Templates for XML External Entity vulnerabilities.

## Usage

To use these templates, you need to have the [Nuclei scanner](https://github.com/projectdiscovery/nuclei) installed.

### Running a Single Template

You can run a specific template against a target URL using the following command:

```bash
nuclei -t auth-bypass/Airflow-unauthorized.yaml -u https://example.com
```

### Running Templates from a Directory

You can also run all templates within a specific category (directory):

```bash
nuclei -t rce/ -u https://example.com
```

## Disclaimer

The templates in this repository are provided for educational and authorized security testing purposes only. Usage of these templates for attacking targets without prior mutual consent is illegal. The author is not responsible for any misuse or damage caused by these templates.

## Contributions

Contributions are welcome. If you have a new template or an improvement, please feel free to open a pull request.
