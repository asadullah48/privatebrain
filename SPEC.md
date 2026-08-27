# PrivateBrain: Local Finance Memory Agent Framework Specification

## 1. Executive Summary & Problem Formulation

High-net-worth individuals, wealth advisors, and corporate treasuries handle confidential financial records—including tax returns (Schedule C, 1099s), private equity capital calls, and bank account numbers (IBANs/SSNs). Transmitting this sensitive context to multi-tenant cloud LLMs introduces severe regulatory non-compliance (GDPR, CCPA, Swiss Banking Secrecy) and corporate data exfiltration risks.

**PrivateBrain** establishes an **air-gapped on-device personal finance memory framework**:
1. **IndexerAgent**: Organizes local financial emails, wealth notes, tax slips, and browsing history into AES-256 encrypted local vector partitions.
2. **MemoryAgent**: Executes zero-knowledge semantic queries across encrypted partitions with ephemeral in-memory context and zero disk writes of unencrypted data.
3. **PrivacyAgent**: Enforces local-only execution constraints, inspects memory requests for PII leakage, and blocks outbound external network sockets with an air-gap egress firewall.

---

## 2. Air-Gapped Local Memory Architecture

```mermaid
graph TD
    PersonalFiles[Local Emails, Wealth Notes, Browsing History] --> Indexer[IndexerAgent<br/>Local Ingestion & Encrypted Embeddings]
    
    subgraph PrivateBrain Air-Gapped Local Runtime
        Indexer --> LocalVault[(AES-256 Encrypted Local Memory Vault)]
        
        UserQuery[User Private Financial Query] --> Privacy[PrivacyAgent<br/>Air-Gap Egress Firewall & PII Redactor]
        Privacy -->|Verified Local-Only| Memory[MemoryAgent<br/>Zero-Knowledge Semantic Vector Retrieval]
        
        Memory <-->|Encrypted Partition Queries| LocalVault
        Memory --> InFlight[Ephemeral Decrypted Scratchpad]
    end
    
    InFlight --> Response[Private Insight / Answer + Zero Cloud Egress Proof]
```

---

## 3. Data Confidentiality & PII Redaction Matrix

| Artifact Type | Storage State | In-Flight Sanitization | Network Egress Policy |
| :--- | :--- | :--- | :--- |
| **Tax Documents (1099/Schedule C)** | AES-256 Encrypted Local Partition | SSN Redacted (`[REDACTED_SSN]`) | Outbound Sockets Blocked ($0.0.0.0/0$) |
| **Private Equity Capital Calls** | AES-256 Encrypted Local Partition | IBAN Redacted (`[REDACTED_IBAN]`) | Outbound Sockets Blocked ($0.0.0.0/0$) |
| **Brokerage Trade Confirmations** | AES-256 Encrypted Local Partition | Account Number Redacted | Outbound Sockets Blocked ($0.0.0.0/0$) |
| **Wealth & Structuring Notes** | AES-256 Encrypted Local Partition | Ephemeral Scratchpad Wiped | Localhost Only ($127.0.0.1$) |

---

## 4. Multi-Agent Topology & Responsibilities

| Agent Name | Core Specialty | Key Performance Metric |
| :--- | :--- | :--- |
| **`IndexerAgent`** | Local document tokenization, encrypted embedding partitioning, tag indexing. | Indexing throughput ($>500\text{ docs/sec}$). |
| **`MemoryAgent`** | Zero-knowledge semantic retrieval, cosine similarity ranking, ephemeral decryption. | Retrieval latency ($<5\text{ms}$). |
| **`PrivacyAgent`** | Air-gap egress interception, PII pattern detection, cryptographic audit signatures. | Zero outbound network leaks ($0\text{ bytes egress}$). |
