# QUANTA-FL
CKKS-Optimized Federated Learning via Model Quantization




## Abstract

QUANTA-FL is a research-oriented framework that investigates the trade-off between communication efficiency, model accuracy, and cryptographic overhead in Federated Learning (FL) systems secured with CKKS Homomorphic Encryption.

The core idea is to integrate **post-training quantization techniques** into FL pipelines in order to reduce ciphertext size and communication cost while preserving acceptable model performance under encrypted aggregation.

This project provides an experimental environment to evaluate:

- Federated Learning under standard conditions  
- Federated Learning with CKKS encryption  
- Federated Learning with CKKS + model quantization optimization  

---

## Research Problem

Federated Learning with Homomorphic Encryption introduces a significant overhead due to:

- Large ciphertext expansion
- High communication bandwidth requirements
- Accumulated computational noise in CKKS
- Encoding inefficiencies for floating-point model parameters

This project addresses the following question:

> How can we minimize communication and encryption overhead in CKKS-based Federated Learning without significantly degrading model accuracy?

---

## Proposed Approach

QUANTA-FL introduces a **quantization-aware federated learning pipeline** integrated with CKKS encryption.

### Key Idea

Reduce the precision of model updates before encryption:

```math
\text{FP32} \rightarrow \text{FP16} \rightarrow \text{(optional INT8)}
