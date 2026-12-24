# Semantic Python Toolkit

A collection of Python utilities for taxonomy management,
ontology engineering, semantic data quality and knowledge
graph automation.

## About the Project

Semantic Python Toolkit is a learning-driven portfolio
project that combines knowledge engineering expertise
with Python programming.

The objective is to gradually develop practical utilities
that automate semantic data-management activities.

## Project 01: Concept Card Generator

### Business Problem

Taxonomy engineers frequently need to review, validate
and present concept metadata in a consistent format.

This utility demonstrates how Python can generate
human-readable taxonomy concept cards and calculate
basic taxonomy statistics.

### Features

- Display taxonomy concept identifiers
- Display preferred labels and definitions
- Represent parent concept identifiers
- Display concept lifecycle status
- Calculate active concept counts
- Calculate active concept percentages
- Normalise taxonomy labels
- Preserve original preferred labels

### Technologies Used

- Python 3
- Visual Studio Code
- GitHub

### Python Concepts Demonstrated

- Variables and assignment
- Strings, integers and floats
- Arithmetic operators
- String methods
- Method chaining
- Formatted strings (f-strings)
- String immutability

## Dataset

The project uses five fictional healthcare taxonomy
concepts for educational purposes.

The dataset does not contain proprietary company data
or authoritative biomedical terminology.

## How to Run

Download the Python file and execute:

```bash
python concept_card_generator.py
```

No external Python libraries are required.

## Sample Output

```text
TAXONOMY SUMMARY

Total Concepts      : 5
Active Concepts     : 4
Deprecated Concepts : 1
Active Percentage   : 80.0%
```

## Development Roadmap

- [x] Concept Card Generator
- [ ] Structured Taxonomy Manager
- [ ] Taxonomy Quality Validator
- [ ] Reusable Semantic Utilities
- [ ] CSV and JSON Taxonomy Processor
- [ ] SKOS and RDF Processor
- [ ] Knowledge Graph Integration
- [ ] AI-powered Semantic Applications


## Week 2 – Python Data Structures

### Lesson 1 – SKOS Label Manager

A Python script demonstrating the application of Python 
fundamentals to SKOS label management and knowledge engineering.

[View Python Script](week_02/lesson_01/skos_label_manager.py)

### Lesson 2 – Concept Metadata Manager

A Python script demonstrating the application of Python 
dictionaries to SKOS metadata management and knowledge engineering.

[View Python Script](week_02/lesson_02/concept_metadata_manager.py)

### Lesson 4 - Ontology Mapping Validator

A python script demonstrating the application of Python
loops to validate ontology mappings

[view Python Script](week_02/lesson_04/ontology_mapping_validator.py)


## Author

Imtiaz Khan

Knowledge Engineering and Semantic Data Management
Professional developing Python and AI skills.

## License

This project is licensed under the MIT License.
taxonomy management, ontology engineering, semantic data quality and knowledge graph automation.

## Current Limitations

This project represents the first stage of the Semantic Python Toolkit.

- Taxonomy concepts are stored using individual Python variables.
- The dataset is currently embedded within the Python script.
- Total and deprecated concept counts are manually supplied.
- Concept metadata validation is not yet automated.
- CSV, JSON, RDF and knowledge graph integration are planned for future versions.

These limitations will be addressed incrementally as the toolkit evolves.
