source_concepts = [
    "ONT001",
    "ONT002",
    "ONT003",
    "ONT004"
]

target_concepts = [
    "EXT001",
    "EXT002",
    "EXT003"
]

valid_relationships = [
    "exactMatch",
    "closeMatch",
    "broadMatch",
    "narrowMatch",
    "relatedMatch"
]

mappings = [
    ("ONT001", "EXT001", "exactMatch"),
    ("ONT002", "EXT002", "closeMatch"),
    ("ONT003", "EXT003", "broadMatch"),
    ("ONT005", "EXT002", "exactMatch"),
    ("ONT004", "EXT009", "closeMatch"),
    ("ONT002", "EXT001", "sameAs"),
    ("ONT001", "EXT001", "exactMatch")
]
#  Task 1 — Loop through mapping records
for mapping in mappings:
    source_id, target_id, relationship = mapping
    # print(f"source concept: {source_id}, target concept: {target_id}, relationship: {relationship}")

#  Task 2 — Validate source concepts
error_source_count = 0
for mapping in mappings:
    source_id = mapping[0]
    if source_id not in source_concepts:
        error_source_count += 1
        # print(f"Error: Invalid source concept {source_id}")
        
# Task 3 — Validate target concepts
error_target_count = 0 
for mapping in mappings:
    target_id = mapping[1]
    if target_id not in target_concepts:
        error_target_count += 1
        # print(f"Error: Invalid target concept {target_id}")

#  Task 4 — Validate mapping relationships
error_relationship_count = 0
for mapping in mappings:
    relationship = mapping[2]
    if relationship not in valid_relationships:
        error_relationship_count += 1
        # print(f"Error: Invalid mapping relationship {relationship}")

#  Task 5 — Detect duplicate mappings
error_duplicate_count = 0   
seen_mappings = set()
for mapping in mappings:
    if mapping in seen_mappings:
        error_duplicate_count += 1
        # print(f"Warning: Duplicate mapping {mapping[0]} -> {mapping[1]} ({mapping[2]})")

    else:
        seen_mappings.add(mapping)

#  Task 6 — Generate a validation report
#  total mapping records, valid mapping relationships, invalid mapping relationships, duplicate mappings

total_mappings = len(mappings)

print("========================================")
print("      ONTOLOGY MAPPING VALIDATOR        ")
print("========================================")

valid_mappings = set()
for mapping in mappings:
    source_id, target_id, relationship = mapping
    if (source_id in source_concepts and
        target_id in target_concepts and
        relationship in valid_relationships and
        mapping not in valid_mappings
        ):
        valid_mappings.add(mapping)
        print(f"Valid mapping: {source_id} -> {target_id} ({relationship})")
print()
print(f"Error: Invalid source concept {source_id}")
print(f"Error: Invalid target concept {target_id}")
print(f"Error: Invalid mapping relationship {relationship}")
print()
print(f"Warning: Duplicate mapping {mapping[0]} -> {mapping[1]} ({mapping[2]})")
print()

print("========================================")
print("         VALIDATION SUMMARY             ")
print("========================================")
print("Total mappings     :", total_mappings)
print("Valid mappings     :", len(valid_mappings))
print("Invalid mappings   :", len(target_concepts))
print("Duplicate mappings :", len(mappings) - len(seen_mappings))
valid_mappings = 0
