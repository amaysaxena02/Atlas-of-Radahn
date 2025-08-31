const form = document.getElementById('promptForm');
const resultImg = document.getElementById('result');

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(form);

    // Show loading GIF
    resultImg.src = "./assets/images/loading.gif";

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            body: formData
        });

        if (response.ok) {
            const blob = await response.blob();
            const url = URL.createObjectURL(blob);
            resultImg.src = url;
        } else {
            alert('Error generating map');
        }
    } catch (err) {
        console.error(err);
        alert('Server error while generating map');
    }
});
