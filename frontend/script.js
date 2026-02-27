let allMovies = [];

fetch("http://127.0.0.1:5000/movies")
    .then(res => res.json())
    .then(data => {
        allMovies = data;
    });

const input = document.getElementById("movieInput");
const suggestionsDiv = document.getElementById("suggestions");

input.addEventListener("input", function () {
    const value = this.value.toLowerCase();
    suggestionsDiv.innerHTML = "";

    if (value.length === 0) return;

    const filtered = allMovies.filter(movie =>
        movie.toLowerCase().includes(value)
    ).slice(0, 5);

    filtered.forEach(movie => {
        const div = document.createElement("div");
        div.textContent = movie;
        div.classList.add("suggestion-item");

        div.onclick = function () {
            input.value = movie;
            suggestionsDiv.innerHTML = "";
        };

        suggestionsDiv.appendChild(div);
    });
});

function getRecommendations() {
    const movie = input.value;

    fetch(`http://127.0.0.1:5000/recommend/${movie}`)
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById("recommendations");
            container.innerHTML = "";

            data.forEach(movie => {
                const card = document.createElement("div");
                card.className = "movie-card";

                card.innerHTML = `
                    <h3>${movie.title}</h3>
                    <img src="${movie.poster}" />
                `;

                container.appendChild(card);
            });
        });
}