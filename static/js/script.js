// Mobile Navigation Menu

const menuToggle = document.getElementById("menu-toggle");
const navLinks = document.querySelector(".nav-links");

// Open and close menu
menuToggle.addEventListener("click", function () {
    navLinks.classList.toggle("active");
});

// Close menu after clicking a navigation link
document.querySelectorAll(".nav-links a").forEach(function (link) {
    link.addEventListener("click", function () {
        navLinks.classList.remove("active");
    });
});
// Scroll to Top Button

const scrollTopBtn = document.getElementById("scrollTopBtn");

window.addEventListener("scroll", function () {

    if (window.scrollY > 300) {
        scrollTopBtn.style.display = "block";
    } else {
        scrollTopBtn.style.display = "none";
    }

});

scrollTopBtn.addEventListener("click", function () {

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });

});
// Typing Animation

const typingText = document.getElementById("typing-text");

const roles = [
    "Aspiring Software Developer",
    "Generative AI Enthusiast",
    "Agentic AI Enthusiast",
    "Java Full Stack Intern"
];

let roleIndex = 0;
let charIndex = 0;
let isDeleting = false;

function typeEffect() {
    const currentRole = roles[roleIndex];

    if (isDeleting) {
        typingText.textContent = currentRole.substring(0, charIndex - 1);
        charIndex--;
    } else {
        typingText.textContent = currentRole.substring(0, charIndex + 1);
        charIndex++;
    }

    let speed = isDeleting ? 50 : 100;

    if (!isDeleting && charIndex === currentRole.length) {
        speed = 1500;
        isDeleting = true;
    } else if (isDeleting && charIndex === 0) {
        isDeleting = false;
        roleIndex = (roleIndex + 1) % roles.length;
        speed = 500;
    }

    setTimeout(typeEffect, speed);
}

typeEffect();
// Contact Form Submission

const contactForm = document.getElementById("contactForm");
const formStatus = document.getElementById("formStatus");

contactForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const submitButton = contactForm.querySelector("button");

    submitButton.disabled = true;
    submitButton.textContent = "Sending...";

    formStatus.textContent = "";

    try {

        const formData = new FormData(contactForm);

        const response = await fetch("/contact", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Something went wrong.");
        }

        formStatus.textContent = result.message;
        formStatus.style.color = "#4ade80";

        contactForm.reset();

    } catch (error) {

        formStatus.textContent = error.message;
        formStatus.style.color = "#ff6b6b";

    } finally {

        submitButton.disabled = false;
        submitButton.textContent = "Send Message";

    }

});