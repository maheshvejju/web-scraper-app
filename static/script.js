const scrapeForm = document.getElementById("scrape-form");
const urlInput = document.getElementById("url-input");
const scrapeButton = document.getElementById("scrape-button");
const loadingIndicator = document.getElementById("loading-indicator");
const errorMessage = document.getElementById("error-message");
const resultsGrid = document.getElementById("results-grid");
const emptyState = document.getElementById("empty-state");

const pageTitle = document.getElementById("page-title");
const headingsList = document.getElementById("headings-list");
const paragraphsList = document.getElementById("paragraphs-list");
const linksList = document.getElementById("links-list");

function setLoadingState(isLoading) {
    loadingIndicator.classList.toggle("hidden", !isLoading);
    scrapeButton.disabled = isLoading;
    scrapeButton.textContent = isLoading ? "Scraping..." : "Scrape Website";
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
}

function hideError() {
    errorMessage.textContent = "";
    errorMessage.classList.add("hidden");
}

function clearResults() {
    pageTitle.textContent = "";
    headingsList.innerHTML = "";
    paragraphsList.innerHTML = "";
    linksList.innerHTML = "";
}

function createListItem(text) {
    const item = document.createElement("li");
    item.textContent = text;
    return item;
}

function renderResults(data) {
    clearResults();

    pageTitle.textContent = data.title || "No title found";

    if (data.headings.length) {
        data.headings.forEach((heading) => {
            headingsList.appendChild(createListItem(heading));
        });
    } else {
        headingsList.appendChild(createListItem("No H1 headings found."));
    }

    if (data.paragraphs.length) {
        data.paragraphs.forEach((paragraph) => {
            const paragraphElement = document.createElement("p");
            paragraphElement.textContent = paragraph;
            paragraphsList.appendChild(paragraphElement);
        });
    } else {
        const paragraphElement = document.createElement("p");
        paragraphElement.textContent = "No paragraphs found.";
        paragraphsList.appendChild(paragraphElement);
    }

    if (data.links.length) {
        data.links.forEach((link) => {
            const item = document.createElement("li");
            const anchor = document.createElement("a");
            anchor.href = link.href;
            anchor.target = "_blank";
            anchor.rel = "noopener noreferrer";
            anchor.textContent = `${link.text} - ${link.href}`;
            item.appendChild(anchor);
            linksList.appendChild(item);
        });
    } else {
        linksList.appendChild(createListItem("No links found."));
    }

    emptyState.classList.add("hidden");
    resultsGrid.classList.remove("hidden");
}

scrapeForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    hideError();
    setLoadingState(true);

    try {
        const response = await fetch("/scrape", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                url: urlInput.value,
            }),
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.error || "Unable to scrape the website.");
        }

        renderResults(result.data);
    } catch (error) {
        clearResults();
        resultsGrid.classList.add("hidden");
        emptyState.classList.remove("hidden");
        showError(error.message || "Something went wrong.");
    } finally {
        setLoadingState(false);
    }
});
