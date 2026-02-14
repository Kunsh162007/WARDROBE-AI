import chromadb
import uuid
import os
import base64
import numpy as np
from pathlib import Path

# Initialize ChromaDB persistent client
client = chromadb.PersistentClient(path="./wardrobe_db")

# Create or get the collection
collection = client.get_or_create_collection(
    name="wardrobe_items",
    metadata={"hnsw:space": "cosine"}  # Use cosine similarity for fashion embeddings
)

# Directory for uploaded images
UPLOAD_DIR = Path("./uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


def save_image_file(image_bytes, filename):
    """
    Persist uploaded image to disk for gallery display.
    Returns the saved filename.
    """
    # Generate unique filename to avoid collisions
    ext = Path(filename).suffix or ".jpg"
    unique_name = f"{uuid.uuid4().hex[:12]}{ext}"
    filepath = UPLOAD_DIR / unique_name
    
    with open(filepath, "wb") as f:
        f.write(image_bytes)
    
    return unique_name


def save_item(embedding, metadata=None, image_filename=None):
    """
    Save an item's embedding, metadata, and image reference to ChromaDB.
    """
    item_id = str(uuid.uuid4())
    
    # Ensure embedding is a list for ChromaDB
    if hasattr(embedding, "tolist"):
        embedding = embedding.tolist()
    
    # Add image filename to metadata if provided
    meta = metadata or {}
    if image_filename:
        meta["image_filename"] = image_filename
    
    # ChromaDB metadata values must be str, int, float, or bool
    # Clean up any nested structures
    clean_meta = {}
    for k, v in meta.items():
        if isinstance(v, (str, int, float, bool)):
            clean_meta[k] = v
        elif isinstance(v, list):
            clean_meta[k] = ", ".join(str(x) for x in v)
        elif v is None:
            clean_meta[k] = ""
        else:
            clean_meta[k] = str(v)
    
    collection.add(
        ids=[item_id],
        embeddings=[embedding],
        metadatas=[clean_meta]
    )
    return item_id


def get_all_items():
    """
    Retrieve all items (metadata and IDs) from the collection.
    """
    results = collection.get()
    items = []
    if results['ids']:
        for i, item_id in enumerate(results['ids']):
            items.append({
                "id": item_id,
                "metadata": results['metadatas'][i] if results['metadatas'] else {},
            })
    return items


def get_item_count():
    """Return the total number of items in the wardrobe."""
    return collection.count()


def get_wardrobe_stats():
    """
    Return comprehensive wardrobe statistics.
    """
    items = get_all_items()
    count = len(items)
    
    # Category breakdown
    categories = {}
    colors = {}
    styles = {}
    
    for item in items:
        meta = item.get("metadata", {})
        
        cat = meta.get("type", "uncategorized")
        categories[cat] = categories.get(cat, 0) + 1
        
        color = meta.get("color", "unknown")
        colors[color] = colors.get(color, 0) + 1
        
        style = meta.get("style", "unknown")
        styles[style] = styles.get(style, 0) + 1
    
    return {
        "total_items": count,
        "categories": categories,
        "colors": colors,
        "styles": styles,
        "estimated_value_usd": count * 35,  # Average item value estimate
        "co2_saved_kg": round(count * 8.2, 1),  # ~8.2 kg CO2 per reused item
    }


def query_similar_items(query_embedding, n_results=5):
    """
    Find items visually similar to the query embedding using cosine similarity.
    """
    if hasattr(query_embedding, "tolist"):
        query_embedding = query_embedding.tolist()

    # Don't request more results than exist
    total = collection.count()
    if total == 0:
        return []
    n = min(n_results, total)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n
    )
    
    similar_items = []
    if results['ids'] and results['ids'][0]:
        for i, item_id in enumerate(results['ids'][0]):
            similar_items.append({
                "id": item_id,
                "metadata": results['metadatas'][0][i],
                "distance": results['distances'][0][i] if 'distances' in results else 0
            })
            
    return similar_items


def delete_item(item_id):
    """
    Delete an item from the wardrobe.
    Also removes the associated image file.
    """
    # Get the item metadata first to find the image
    try:
        result = collection.get(ids=[item_id])
        if result['metadatas'] and result['metadatas'][0]:
            image_file = result['metadatas'][0].get('image_filename')
            if image_file:
                filepath = UPLOAD_DIR / image_file
                if filepath.exists():
                    filepath.unlink()
        
        collection.delete(ids=[item_id])
        return True
    except Exception:
        return False


def clear_store():
    """Reset the entire wardrobe."""
    # Clear uploaded images
    for f in UPLOAD_DIR.iterdir():
        if f.is_file():
            f.unlink()
    
    client.delete_collection("wardrobe_items")
    global collection
    collection = client.get_or_create_collection(
        name="wardrobe_items",
        metadata={"hnsw:space": "cosine"}
    )
