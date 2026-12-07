document.addEventListener("DOMContentLoaded", function () {

    const input = document.querySelector(".search-box");
    const button = document.querySelector(".search-btn");
    const products = document.querySelectorAll(".product-card");

    function searchProducts() {
        const keyword = input.value.trim().toLowerCase();

        products.forEach(product => {
            const name = product.querySelector("h3").textContent.toLowerCase();

            product.style.display = name.includes(keyword) ? " " : "none";
        });
    }

    button.addEventListener("click", searchProducts);

    input.addEventListener("input", searchProducts);

});