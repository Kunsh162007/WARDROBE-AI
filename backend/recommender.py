from llm_reasoning import select_best_outfit


def recommend_outfit(items, occasion, weather, user_profile=None):
    """
    Orchestrates the recommendation process.
    Passes user profile context to the LLM for personalized recommendations.
    """
    if not items:
        return "No items available in wardrobe. Upload some clothes first! 👗"

    outfit_description = select_best_outfit(items, occasion, weather, user_profile)
    
    return outfit_description
