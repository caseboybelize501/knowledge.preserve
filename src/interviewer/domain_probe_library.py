from typing import List, Dict

# Domain probe libraries (12 domains pre-loaded)
DOMAIN_PROBE_LIBRARY = {
    "traditional agriculture": [
        "What are the signs that indicate the soil is ready for planting?",
        "How do you know when a crop needs more water?",
        "What happens if you plant at the wrong time of year?",
        "Can you describe how you prepare the land for different crops?",
        "What are the traditional methods for pest control in your area?"
    ],
    "boat/tool building": [
        "What materials do you prefer to use and why?",
        "How do you know when a tool needs repair?",
        "What is the most challenging part of making this tool?",
        "Can you show me how you would fix a broken part?",
        "What techniques have been passed down through generations?"
    ],
    "textile crafts": [
        "How do you choose the right thread for different fabrics?",
        "What is the most difficult part of weaving this pattern?",
        "How do you know when a piece is finished?",
        "What are the traditional colors used in your community?",
        "Can you explain how you learned to make this technique?"
    ],
    "folk medicine": [
        "What are the most important plants for treating common ailments?",
        "How do you know when a remedy is ready to use?",
        "What happens if someone uses the wrong plant?",
        "Can you tell me about a time when your remedy worked?",
        "How did you learn these healing practices?"
    ],
    "food preservation": [
        "What are the signs that food is spoiling?",
        "How do you know when it's safe to eat preserved food?",
        "What happens if you preserve something incorrectly?",
        "Can you show me how you would prepare a specific food item?",
        "What traditional methods do you use for storage?"
    ],
    "weather/navigation reading": [
        "How do you read the clouds to predict weather?",
        "What are the signs that indicate a storm is coming?",
        "How do you know when it's safe to travel?",
        "Can you explain how you navigate without modern tools?",
        "What changes in the environment tell you about seasons?"
    ],
    "animal husbandry": [
        "How do you know when an animal is healthy?",
        "What are the signs that an animal needs special care?",
        "How do you feed animals during different seasons?",
        "Can you describe how you would treat a sick animal?",
        "What traditional practices do you use for breeding?"
    ],
    "water management": [
        "How do you know when the water source is clean?",
        "What are the signs that a water system needs repair?",
        "How do you prevent water from spoiling?",
        "Can you explain how you would fix a broken irrigation system?",
        "What traditional methods do you use for water conservation?"
    ],
    "oral history/genealogy": [
        "Who were the most important people in your family's history?",
        "How do you remember all these stories over time?",
        "What happened when your ancestors moved to a new place?",
        "Can you tell me about a significant event that shaped your community?",
        "How do you pass down these stories to younger generations?"
    ],
    "music/song tradition": [
        "What is the meaning behind this song?",
        "How do you know when a melody is complete?",
        "What are the traditional instruments used in your songs?",
        "Can you show me how to play this particular tune?",
        "How did you learn these musical traditions?"
    ],
    "architectural craft": [
        "How do you know when a building is structurally sound?",
        "What materials do you prefer for different parts of construction?",
        "How do you ensure a structure can withstand weather conditions?",
        "Can you explain how you would build a specific type of shelter?",
        "What traditional techniques have been passed down through generations?"
    ],
    "ecosystem knowledge": [
        "How do you know when an ecosystem is healthy?",
        "What are the signs that an environment is changing?",
        "How do you identify different species in your area?",
        "Can you explain how you would protect a fragile ecosystem?",
        "What traditional practices help maintain biodiversity?"
    ]
}

async def get_domain_probes(domain: str, depth_level: int = 0) -> List[str]:
    if domain in DOMAIN_PROBE_LIBRARY:
        return DOMAIN_PROBE_LIBRARY[domain]
    else:
        # Return default probes for unknown domains
        return [
            "What is the most important aspect of this knowledge?",
            "How do you know when this technique works?",
            "Can you explain how you learned this practice?",
            "What makes this approach unique?",
            "What would happen if someone did it differently?"
        ]