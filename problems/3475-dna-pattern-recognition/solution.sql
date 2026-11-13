SELECT 
    sample_id,
    dna_sequence,
    species,
    IF(dna_sequence REGEXP '^ATG[A-Z]*$', 1, 0) has_start,
    IF(
        dna_sequence REGEXP '^[A-Z]*TAA$' OR 
        dna_sequence REGEXP '^[A-Z]*TAG$' OR 
        dna_sequence REGEXP '^[A-Z]*TGA$', 
        1, 0
    ) has_stop,
    IF(dna_sequence REGEXP '^[A-Z]*(ATAT)+[A-Z]*$', 1, 0) has_atat,
    IF(dna_sequence REGEXP '^[A-Z]*G{3,}[A-Z]*$', 1, 0) has_ggg
FROM Samples;
