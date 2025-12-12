let img = document.createElement("img");

if (show.image && show.image.medium) {
    img.src = show.image.medium;
} else {
    img.src = "https://placehold.co/210x295?text=Not%20Found";
}

img.alt = show.name;
