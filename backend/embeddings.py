from storage import save_item, get_all_items, query_similar_items, save_image_file


def store_embedding(embedding, metadata=None, image_filename=None):
    """
    Store a clothing item's visual embedding and metadata.
    Optionally links to a saved image file for gallery display.
    """
    return save_item(embedding, metadata, image_filename)


def search_similar(query_embedding=None):
    """
    If a query_embedding is provided, perform vector similarity search.
    Otherwise, return all items (used for global recommendations).
    """
    if query_embedding is None:
        return get_all_items()
    
    return query_similar_items(query_embedding)
