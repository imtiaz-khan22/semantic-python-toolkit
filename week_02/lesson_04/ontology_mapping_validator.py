# Source taxonomy
source_concepts = [
    "ONT001",
    "ONT002",
    "ONT003",
    "ONT004"
]

# Target vocabulary
target_concepts = [
    "EXT001",
    "EXT002",
    "EXT003"
]

# Allowed mapping relationships
valid_relationships = [
    "exactMatch",
    "closeMatch",
    "broadMatch",
    "narrowMatch",
    "relatedMatch"
]

# Mapping records
mappings = [
    ("ONT001", "EXT001", "exactMatch"),
    ("ONT002", "EXT002", "closeMatch"),
    ("ONT003", "EXT003", "broadMatch"),
    ("ONT005", "EXT002", "exactMatch"),
    ("ONT004", "EXT009", "closeMatch"),
    ("ONT002", "EXT001", "sameAs"),
    ("ONT001", "EXT001", "exactMatch")
]

# Initialize counters and set
valid_count = 0
invalid_count = 0
duplicate_count = 0
seen_mappings = set()

print("=" * 45)
print("         ONTOLOGY MAPPING VALIDATOR")
print("=" * 45)
print()

# Validate each mapping
for mapping in mappings:

    # Unpack the tuple
    source_id, target_id, relationship = mapping

    # Check for duplicate mappings
    if mapping in seen_mappings:
        duplicate_count += 1
        print(f"WARNING: Duplicate mapping {source_id} -> {target_id} ({relationship})")
        continue

    # Record the mapping
    seen_mappings.add(mapping)

    # Validate source concept
    if source_id not in source_concepts:
        invalid_count += 1
        print(f"ERROR: Invalid source concept {source_id}")
        continue

    # Validate target concept
    if target_id not in target_concepts:
        invalid_count += 1
        print(f"ERROR: Invalid target concept {target_id}")
        continue

    # Validate relationship
    if relationship not in valid_relationships:
        invalid_count += 1
        print(f"ERROR: Invalid mapping relationship {relationship}")
        continue

    # Mapping passed all validation checks
    valid_count += 1
    print(f"VALID: {source_id} -> {target_id} ({relationship})")

# Generate validation summary
print()
print("=" * 45)
print("            VALIDATION SUMMARY")
print("=" * 45)

print(f"Total mappings     : {len(mappings)}")
print(f"Valid mappings     : {valid_count}")
print(f"Invalid mappings   : {invalid_count}")
print(f"Duplicate mappings : {duplicate_count}")
