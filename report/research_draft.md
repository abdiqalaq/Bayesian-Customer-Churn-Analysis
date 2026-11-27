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

## 6. Bayesian Methodology

### 6.1 Beta-Binomial Model

The Beta-Binomial model will be used to estimate customer churn probabilities across different contract types.

### 6.2 Prior Distribution

A Beta(1,1) prior distribution will be adopted, representing a uniform initial belief about the probability of customer churn.

### 6.3 Likelihood Function

Customer churn is a binary outcome. Therefore, the number of customers who churn within each contract group will be modelled using a Binomial distribution.

### 6.4 Posterior Distribution

The posterior distribution is obtained by combining the prior distribution with the observed customer churn data.

Posterior distribution:

Beta(1 + k, 1 + n - k)

Where n represents the total number of customers and k represents the number of customers who churned.

The posterior mean is calculated as:

(1 + k) / (2 + n)

### 6.5 Bayesian Hypothesis Testing

Posterior probabilities and 95% credible intervals will be used to evaluate differences in churn probabilities between contract groups.

Monte Carlo simulation will be used to estimate the posterior probability that month-to-month contract customers have higher churn probabilities than two-year contract customers.

The findings will be interpreted as statistical associations rather than causal relationships.

## 7. Data Collection and Preprocessing

### 7.1 Data Source

The study uses the IBM Telco Customer Churn dataset, obtained from the official IBM GitHub repository. The dataset contains 7,043 customer records and 21 variables representing customer demographics, subscription services, billing information and churn status.

### 7.2 Data Cleaning

The initial data quality assessment identified no duplicate records or duplicate customer identifiers. However, converting TotalCharges from string to numeric format revealed 11 missing values.

All 11 affected customers had zero tenure. Consequently, their missing TotalCharges values were replaced with zero, under the assumption that no accumulated charges had been recorded.

The target variable, Churn, was converted into binary format, where 1 represents customers who churned and 0 represents customers who remained.

Following preprocessing, the dataset retained all 7,043 records and 21 variables, with no remaining missing values.

### 7.3 Customer Churn Distribution

Of the 7,043 customers, 1,869 had churned, while 5,174 remained with the company. The observed overall churn rate was 26.54%.

This distribution indicates class imbalance, which will be considered during model evaluation.
