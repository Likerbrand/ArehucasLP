window.onload = function() {
    const popupContainer = document.getElementById('popup-container');
    // Show the pop-up
    popupContainer.classList.add('visible');

    // Hide the pop-up after 10 seconds
    setTimeout(function() {
        popupContainer.classList.remove('visible');
    }, 10000);
};
