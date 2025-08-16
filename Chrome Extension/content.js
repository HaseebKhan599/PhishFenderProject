// Function to analyze web page content for phishing indicators
function analyzePageContent() {
    // Perform content analysis tasks here
    console.log("Analyzing web page content for phishing indicators...");
}

// Call the analyzePageContent function when the page has finished loading
window.addEventListener('load', analyzePageContent);


//code added for integration of ML model with chrome extension

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    if (message.action === 'predictPhishing') {
        // Example feature data, replace this with actual data from your extension
        const features = {
            length_url: 60,
            length_hostname: 20,
            ip: 0,
            nb_dots: 3,
            nb_hyphens: 1,
            // ... add all the necessary features here
        };

        fetch('http://127.0.0.1:5000/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(features),
        })
        .then(response => response.json())
        .then(data => {
            console.log('Prediction:', data.prediction);
            sendResponse({prediction: data.prediction});
        })
        .catch((error) => {
            console.error('Error:', error);
            sendResponse({error: 'Prediction failed'});
        });

        // Indicate that we will send a response asynchronously
        return true;
    }
});
