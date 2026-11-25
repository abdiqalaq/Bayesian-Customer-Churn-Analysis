# Bayesian Estimation and Prediction of Customer Churn: Evidence from an IBM Telecommunications Sample Dataset

## 1. Introduction and Background

Customer churn refers to the process through which customers discontinue their relationship with a business or service provider. In the telecommunications industry, customer churn presents a significant challenge because it affects revenue, customer retention and long-term business growth.

Identifying customers who are likely to discontinue their services can help telecommunications companies develop effective customer retention strategies.

Bayesian statistics provides a framework for analysing customer churn by combining prior knowledge with observed data to estimate probabilities and quantify uncertainty. Unlike conventional approaches that rely solely on point estimates, Bayesian methods provide posterior distributions that allow researchers to assess uncertainty in their findings.

This study applies Bayesian statistical methods to the IBM Telco Customer Churn dataset to investigate factors associated with customer churn and estimate churn probabilities.

## 2. Problem Statement

Telecommunications companies face challenges in identifying customers who are likely to discontinue their services. Although customer characteristics such as contract type, tenure, monthly charges and technical support may be associated with churn, uncertainty remains regarding the strength of these relationships.

This study addresses this problem by applying Bayesian statistical methods to estimate customer churn probabilities, evaluate relevant hypotheses and quantify uncertainty in the findings.

## 3. Research Objectives

### 3.1 General Objective

To apply Bayesian statistical methods to analyse and predict customer churn using the IBM Telco Customer Churn dataset.

### 3.2 Specific Objectives

1. To clean and preprocess the customer churn dataset.
2. To explore customer characteristics associated with churn.
3. To estimate customer churn probabilities using the Beta-Binomial Bayesian model.
4. To evaluate customer churn hypotheses using posterior probabilities and credible intervals.
5. To develop and evaluate a Bayesian logistic regression model for customer churn prediction.

## 4. Research Question

To what extent are contract type, customer tenure, monthly charges and technical support associated with customer churn, and how can Bayesian statistical methods quantify uncertainty in these relationships?

## 5. Research Hypotheses

The study investigates four directional hypotheses using Bayesian statistical methods.

### H1: Contract Type

Customers with month-to-month contracts have a higher probability of churn than customers with two-year contracts.

### H2: Customer Tenure

Customers with longer tenure have lower odds of churn, holding other selected variables constant.

### H3: Monthly Charges

Customers with higher monthly charges have higher odds of churn, holding other selected variables constant.

### H4: Technical Support

Customers who receive technical support have lower odds of churn than customers without technical support, holding other selected variables constant.

These hypotheses will be evaluated using posterior probabilities and 95% credible intervals obtained from the Beta-Binomial model and Bayesian logistic regression.
