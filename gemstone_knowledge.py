"""
Gemstone Knowledge Base for RAG
This contains expert knowledge about identifying real vs fake gemstones
"""

GEMSTONE_KNOWLEDGE = [
    # Diamond
    {
        "gemstone": "Diamond",
        "category": "identification",
        "content": """Diamond Identification Guide:
        - Real diamonds have high refractive index causing brilliant sparkle
        - Natural diamonds often have tiny inclusions visible under magnification
        - Diamonds disperse light into rainbow colors (fire)
        - Real diamonds don't fog up when you breathe on them (heat disperses quickly)
        - Natural diamonds may have slight color tints (D-Z scale)
        - Look for sharp, precise facet edges in well-cut diamonds"""
    },
    {
        "gemstone": "Diamond",
        "category": "fake_indicators",
        "content": """Fake Diamond Indicators:
        - Cubic Zirconia (CZ): More colorful flashes, heavier than diamond, no inclusions
        - Moissanite: Double refraction visible, more fire than diamond
        - Glass: Rounded facet edges, bubbles inside, scratches easily
        - White Sapphire: Less brilliance and fire than diamond
        - Crystal/Quartz: Lower refractive index, less sparkle
        - Fake diamonds often look 'too perfect' with no inclusions"""
    },
    
    # Ruby
    {
        "gemstone": "Ruby",
        "category": "identification",
        "content": """Ruby Identification Guide:
        - Natural rubies have 'silk' - fine needle-like inclusions of rutile
        - Color ranges from pinkish-red to deep blood red (pigeon blood is most valued)
        - Natural rubies show color zoning - uneven color distribution
        - Rubies fluoresce under UV light (strong red glow)
        - Natural rubies have fingerprint inclusions and crystal inclusions
        - Slight purple or orange secondary hues are common"""
    },
    {
        "gemstone": "Ruby",
        "category": "fake_indicators",
        "content": """Fake Ruby Indicators:
        - Glass-filled rubies: Visible bubbles, flash effect under magnification
        - Synthetic rubies: Too perfect, curved growth lines (flame fusion)
        - Red glass: Bubbles, conchoidal fractures, low hardness
        - Garnet: Darker, no fluorescence, different crystal structure
        - Red spinel: Single refractive, no silk inclusions
        - Composite rubies: Visible layers, different lusters between layers"""
    },
    
    # Emerald
    {
        "gemstone": "Emerald",
        "category": "identification",
        "content": """Emerald Identification Guide:
        - Natural emeralds almost always have inclusions ('jardin' - garden)
        - Three-phase inclusions are characteristic (solid, liquid, gas)
        - Color should be vivid green with possible blue or yellow secondary hues
        - Natural emeralds have lower brilliance than other beryls
        - Trapiche emeralds show distinctive star pattern
        - Colombian emeralds often have calcite and pyrite inclusions"""
    },
    {
        "gemstone": "Emerald",
        "category": "fake_indicators",
        "content": """Fake Emerald Indicators:
        - Synthetic emeralds: Too clean, chevron growth patterns
        - Glass: Bubbles, swirl marks, too transparent
        - Green glass doublets: Visible seam at girdle
        - Dyed quartz: Unnatural color concentration in fractures
        - Chrome diopside: Different crystal structure, more brittle
        - Green tourmaline: Different pleochroism pattern"""
    },
    
    # Sapphire
    {
        "gemstone": "Sapphire",
        "category": "identification", 
        "content": """Sapphire Identification Guide:
        - Natural sapphires have silk inclusions (rutile needles)
        - Color zoning is common - bands of different blue intensities
        - Kashmir sapphires have velvety appearance from microscopic inclusions
        - Sapphires show dichroism - different colors from different angles
        - Natural fingerprint inclusions and crystal inclusions
        - May have color-change properties (alexandrite effect)"""
    },
    {
        "gemstone": "Sapphire",
        "category": "fake_indicators",
        "content": """Fake Sapphire Indicators:
        - Synthetic sapphires: Curved growth lines, gas bubbles
        - Glass: Too transparent, bubbles, low hardness
        - Blue spinel: Single refractive, no silk
        - Tanzanite: Trichroic (3 colors), softer than sapphire
        - Iolite: Strong pleochroism, lower hardness
        - Diffusion treated: Color concentrated at surface, visible at facet junctions"""
    },
    
    # Pearl
    {
        "gemstone": "Pearl",
        "category": "identification",
        "content": """Pearl Identification Guide:
        - Natural pearls have gritty texture when rubbed against teeth
        - Surface shows overlapping platelet structure under magnification
        - Natural pearls have irregular shapes (baroque)
        - Overtones and orient (iridescence) visible on surface
        - Drill holes show layered nacre structure
        - Natural pearls have varying thickness of nacre layers"""
    },
    {
        "gemstone": "Pearl",
        "category": "fake_indicators",
        "content": """Fake Pearl Indicators:
        - Plastic/glass pearls: Smooth against teeth, uniform surface
        - Shell pearls: Too perfect, uniform size and color
        - Majorica pearls: Glass core with coating
        - Painted beads: Coating flakes off, visible brush strokes
        - Very uniform round shape in natural-claimed pearls is suspicious
        - Drill holes in fakes show single material, no layers"""
    },
    
    # Amethyst
    {
        "gemstone": "Amethyst",
        "category": "identification",
        "content": """Amethyst Identification Guide:
        - Natural amethyst shows color zoning - angular bands of purple
        - Contains tiger stripes or chevron patterns in Brazilian amethyst
        - May have negative crystals or two-phase inclusions
        - Color ranges from light lavender to deep purple
        - Natural amethyst may have slight inclusions visible
        - Dichroism visible - purple and reddish-purple from different angles"""
    },
    {
        "gemstone": "Amethyst",
        "category": "fake_indicators",
        "content": """Fake Amethyst Indicators:
        - Glass: Bubbles, too transparent, no color zoning
        - Synthetic amethyst: Too perfect, breadcrumb inclusions
        - Dyed quartz: Color concentrated in fractures
        - Uniform color without natural zoning is suspicious
        - Plastic: Warm to touch, very light weight
        - Very deep color at low price is suspicious"""
    },
    
    # Opal
    {
        "gemstone": "Opal",
        "category": "identification",
        "content": """Opal Identification Guide:
        - Natural opals show play of color - flashing spectral colors
        - Pattern types: harlequin, pinfire, broadflash, rolling flash
        - Body color varies: white, black, crystal, boulder
        - Natural opals have irregular color patterns
        - May show potch (colorless opal) attached
        - Surface may show natural crazing in some specimens"""
    },
    {
        "gemstone": "Opal",
        "category": "fake_indicators",
        "content": """Fake Opal Indicators:
        - Opal doublets/triplets: Visible layers from side view
        - Synthetic opals: Lizard skin pattern, column structure
        - Plastic opals: Too uniform pattern, warm to touch
        - Very regular, repeating patterns indicate synthetic
        - Gilson synthetic: Distinctive column structure visible
        - Sugar-treated opals: Enhanced black color, may deteriorate"""
    },
    
    # General fake detection
    {
        "gemstone": "General",
        "category": "fake_detection_tips",
        "content": """General Fake Detection Tips:
        - Price too good to be true usually means fake
        - Perfectly flawless stones at low prices are suspicious
        - Check for bubbles (indicates glass or synthetic)
        - Look for mold marks or seams (indicates casting)
        - Natural gems have imperfections; perfection suggests fake
        - Color saturation that's too even may indicate treatment
        - Check weight - many fakes have different density than real gems
        - Surface should not have coating that scratches off"""
    },
    {
        "gemstone": "General",
        "category": "visual_analysis",
        "content": """Visual Analysis Techniques:
        - Examine under different lighting conditions
        - Use magnification to look for inclusions
        - Check color consistency throughout the stone
        - Look at facet edges - should be sharp in quality cuts
        - Examine through the stone for internal features
        - Check for surface treatments or coatings
        - Compare brilliance and fire to known standards
        - Look for signs of enhancement (filled fractures, coatings)"""
    }
]


def get_all_knowledge_texts():
    """Returns all knowledge as a list of texts for embedding"""
    return [item["content"] for item in GEMSTONE_KNOWLEDGE]


def get_all_knowledge_with_metadata():
    """Returns knowledge with metadata for ChromaDB"""
    texts = []
    metadatas = []
    ids = []
    
    for i, item in enumerate(GEMSTONE_KNOWLEDGE):
        texts.append(item["content"])
        metadatas.append({
            "gemstone": item["gemstone"],
            "category": item["category"]
        })
        ids.append(f"gem_{i}")
    
    return texts, metadatas, ids

