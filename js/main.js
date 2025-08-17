document.addEventListener('DOMContentLoaded', function() {
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();

            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });

    // Fade-in animation on scroll
    const faders = document.querySelectorAll('.fade-in-up');

    const appearOptions = {
      threshold: 0.5,
      rootMargin: "0px 0px -100px 0px"
    };

    const appearOnScroll = new IntersectionObserver(function(
      entries,
      appearOnScroll
    ) {
      entries.forEach(entry => {
        if (!entry.isIntersecting) {
          return;
        }
        entry.target.classList.add('visible');
        appearOnScroll.unobserve(entry.target);
      });
    },
    appearOptions);

    faders.forEach(fader => {
      appearOnScroll.observe(fader);
    });

    // FAQ Accordion
    const faqItems = document.querySelectorAll('.faq-item');

    faqItems.forEach((item, index) => {
        const question = item.querySelector('.faq-question');
        const answer = item.querySelector('.faq-answer');

        // Set ARIA attributes and tabindex
        question.setAttribute('role', 'button');
        question.setAttribute('tabindex', '0');
        question.setAttribute('aria-expanded', 'false');
        answer.setAttribute('id', `faq-answer-${index + 1}`); // Ensure IDs are unique
        question.setAttribute('aria-controls', `faq-answer-${index + 1}`);

        question.addEventListener('click', () => {
            const isExpanded = question.getAttribute('aria-expanded') === 'true';
            item.classList.toggle('active');
            question.setAttribute('aria-expanded', !isExpanded);
        });

        question.addEventListener('keydown', (event) => {
            if (event.key === 'Enter' || event.key === ' ' || event.key === 'Spacebar') { // 'Spacebar' for older browsers
                event.preventDefault(); // Prevent scrolling when spacebar is pressed
                question.click(); // Simulate a click
            }
        });
    });
});
