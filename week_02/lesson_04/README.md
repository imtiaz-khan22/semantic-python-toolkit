# Ontology Mapping Validator

## Project Overview

A lightweight Python-based ontology mapping validation tool designed to identify data quality issues in mappings between enterprise taxonomies, ontologies and external controlled vocabularies.

This project demonstrates how fundamental Python programming concepts can be applied to semantic data management, ontology alignment and data quality automation.

## Business Problem

Enterprise organisations often maintain multiple taxonomies, ontologies and controlled vocabularies to support data interoperability, information retrieval, master data management and knowledge graph applications.

Mappings between these semantic resources may contain data quality issues such as:

- Invalid or non-existent source concept identifiers.
- Invalid or non-existent target concept identifiers.
- Unsupported mapping relationships.
- Duplicate mapping records.

These issues can negatively impact downstream applications, semantic interoperability and data consistency.

The Ontology Mapping Validator automates basic mapping quality checks and generates a validation summary to support ontology governance.

## Validation Rules

| Rule | Description | Severity |
|---|---|---|
| Source concept validation | Verify that the source concept exists in the source taxonomy. | Error |
| Target concept validation | Verify that the target concept exists in the target vocabulary. | Error |
| Relationship validation | Verify that the mapping relationship is permitted. | Error |
| Duplicate detection | Identify previously encountered identical mapping records. | Warning |

### Supported SKOS Mapping Relationships

| Relationship | Description |
|---|---|
| `exactMatch` | Concepts considered interchangeable across a wide range of information retrieval applications. |
| `closeMatch` | Concepts sufficiently similar for some information retrieval applications. |
| `broadMatch` | The target concept is broader than the source concept. |
| `narrowMatch` | The target concept is narrower than the source concept. |
| `relatedMatch` | Concepts have an associative semantic relationship. |

## Python Concepts Used

| Concept | Application |
|---|---|
| Variables | Store validation counters and data. |
| Lists | Store source concepts, target concepts and mapping records. |
| Tuples | Represent individual ontology mappings. |
| Tuple unpacking | Extract source, target and relationship values. |
| Sets | Track previously encountered mappings and identify duplicates. |
| For loops | Iterate through mapping records. |
| Conditional statements | Apply mapping validation rules. |
| Membership operators | Check the existence of concepts and relationships. |
| Counters | Calculate validation statistics. |
| F-strings | Generate readable validation messages and reports. |

## Example Mapping Record

Each mapping is represented as a tuple containing three elements:

```python
("ONT001", "EXT001", "exactMatch")
```

- `ONT001` — Source concept identifier.
- `EXT001` — Target concept identifier.
- `exactMatch` — SKOS mapping relationship.

Multiple mappings are stored in a Python list.

## How to Run the Script

### Prerequisites

- Python 3.x
- No external Python libraries required.

### Step 1: Clone the repository

```bash
git clone https://github.com/imtiaz-khan22/semantic-python-toolkit.git
```

### Step 2: Navigate to the project directory

```bash
cd semantic-python-toolkit/week_02/lesson_04
```

### Step 3: Execute the Python script

```bash
python ontology_mapping_validator.py
```

## Sample Output

```text
========================================
      ONTOLOGY MAPPING VALIDATOR
========================================

VALID: ONT001 -> EXT001 (exactMatch)
VALID: ONT002 -> EXT002 (closeMatch)
VALID: ONT003 -> EXT003 (broadMatch)

ERROR: Invalid source concept ONT005
ERROR: Invalid target concept EXT009
ERROR: Invalid mapping relationship sameAs

WARNING: Duplicate mapping ONT001 -> EXT001 (exactMatch)

========================================
         VALIDATION SUMMARY
========================================

Total mappings     : 7
Valid mappings     : 3
Invalid mappings   : 3
Duplicate mappings : 1
```

Duplicate records are counted separately from valid and invalid records to avoid double counting.

## Applications in Ontology Management

The project demonstrates foundational capabilities applicable to:

- **Ontology alignment:** Validating mappings between internal and external semantic resources.
- **Semantic data quality:** Identifying incorrect identifiers, unsupported relationships and duplicate records.
- **Ontology governance:** Enforcing mapping standards before publication.
- **Reference data management:** Supporting consistency across enterprise controlled vocabularies.
- **Master data management:** Supporting quality checks for semantic mappings used in MDM integration.
- **Knowledge graph engineering:** Performing preliminary validation before ingesting mapping relationships into knowledge graphs.
- **Data engineering:** Establishing a foundation for automated semantic data validation pipelines.

## Current Scope and Limitations

The current implementation uses sample datasets stored directly in Python and performs structural and rule-based mapping validation.

It does not assess the actual semantic correctness of mappings, perform automated ontology alignment or provide complete SKOS conformance validation.

## Future Enhancements

- Import mapping records from CSV, Excel and JSON files.
- Export validation results and error reports.
- Introduce reusable validation functions.
- Implement RDF processing using RDFLib.
- Validate semantic constraints using SHACL.
- Integrate with ontology repositories and knowledge graph databases.
- Develop automated mapping quality monitoring.

## Learning Objective

This project is part of the Semantic Python Toolkit, a progressive learning initiative focused on applying Python programming to taxonomy management, ontology engineering, semantic data quality and knowledge graph development.

**Author:** Imtiaz Khan  
**Project:** Semantic Python Toolkit  
**Learning Milestone:** Week 2 — Lesson 4
