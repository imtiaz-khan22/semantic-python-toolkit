
# ========================================
# Project: Concept Card Generator
# Author: Imtiaz Khan
# Description: Display taxonomy concept
# metadata and calculate basic statistics
# ========================================
#  Store the metadata for the first taxonomy concept
concept_id1 = "HC001"
preferred_label1 = "Healthcare Professional"
definition1 = "An individual qualified to provide healthcare services."
parent_concept1 = "HC000"
status1 = "Active"
print("========================================")
print("    TAXONOMY CONCEPT CARD     ")
print("========================================")
print()
print(f"Concept ID           : {concept_id1}")
print(f"Preferred Label      : {preferred_label1}")
print(f"Definition           : {definition1}")
print(f"Parent Concept       : {parent_concept1}")
print(f"Status               : {status1}")
print()
print("========================================")

# Store the metadata for the second taxonomy concept
concept_id2 = "HC002"
preferred_label2 = "Physician"
definition2 = "A healthcare professional qualified to practise medicine."
parent_concept2 = "HC001"
status2 = "Active"
print()
print(f"Concept ID           : {concept_id2}")
print(f"Preferred Label      : {preferred_label2}")
print(f"Definition           : {definition2}")
print(f"Parent Concept       : {parent_concept2}")
print(f"Status               : {status2}")
print()
print("========================================")

# Store the metadata for the third taxonomy concept
concept_id3 = "HC003"
preferred_label3 = "Cardiologist"
definition3 = "A physician specialising in cardiovascular conditions."
parent_concept3 = "HC002"
status3 = "Active"
print()
print(f"Concept ID           : {concept_id3}")
print(f"Preferred Label      : {preferred_label3}")
print(f"Definition           : {definition3}")
print(f"Parent Concept       : {parent_concept3}")
print(f"Status               : {status3}")
print()
print("========================================")

# Store the metadata for the fourth taxonomy concept
concept_id4 = "HC004"
preferred_label4 = "Medical Device"
definition4 = "An instrument or apparatus intended for medical purposes."
parent_concept4 = "HC000"
status4 = "Active"
print()
print(f"Concept ID           : {concept_id4}")
print(f"Preferred Label      : {preferred_label4}")
print(f"Definition           : {definition4}")
print(f"Parent Concept       : {parent_concept4}")
print(f"Status               : {status4}")
print()
print("========================================")

# Store the metadata for the fifth taxonomy concept
concept_id5 = "HC005"
preferred_label5 = "Medical Equipment"
definition5 = "Equipment intended for use in healthcare settings."
parent_concept5 = "HC000"
status5 = "Deprecated"
print()
print(f"Concept ID           : {concept_id5}")
print(f"Preferred Label      : {preferred_label5}")
print(f"Definition           : {definition5}")
print(f"Parent Concept       : {parent_concept5}")
print(f"Status               : {status5}")
print()
print("========================================")
print()

# calculate taxonomy statistics
print("========================================")
print("           TAXONOMY SUMMARY             ")
print("========================================")
total_concepts = 5
total_concepts = 5
deprecated_concepts = 1

active_concepts = total_concepts - deprecated_concepts
active_percentage = active_concepts / total_concepts * 100

print(f"Total Concepts      : {total_concepts}")
print(f"Active Concepts     : {active_concepts}")
print(f"Deprecated Concepts : {deprecated_concepts}")
print(f"Active Percentage   : {active_percentage}%")
print()
print("========================================")

# Normalise the preferred_label
preferred_label = "  Healthcare Professional  "
normalised_label = preferred_label.strip().lower()

print(f"Original Label   : {preferred_label}")
print(f"Normalised Label : {normalised_label}")
