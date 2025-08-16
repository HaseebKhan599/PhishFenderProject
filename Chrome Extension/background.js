// Function to handle extension initialization
function initializeExtension() {
    // Perform initialization tasks here
    console.log("PhishFender extension initialized.");
}

// Event listener for extension installation or update
chrome.runtime.onInstalled.addListener((details) => {
    if (details.reason === 'install' || details.reason === 'update') {
        initializeExtension();
    }
});

// Event listener for browser tab activation
chrome.tabs.onActivated.addListener((activeInfo) => {
    // Perform tasks when a tab is activated
    console.log("Tab activated:", activeInfo);
});

// Event listener for messages from content scripts
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    // Handle messages from content scripts
    console.log("Message received from content script:", message);
    // Example: Send a response back to the content script
    // sendResponse({ data: "Response from background script" });
});

// Additional functionality can be added as needed

//code added for integration of ML model with chrome extension

// // background.js
// chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
//     if (message.action === 'predictPhishing') {
//         const features = message.data;

//         fetch('http://127.0.0.1:5000/predict', {
//             method: 'POST',
//             headers: {
//                 'Content-Type': 'application/json',
//             },
//             body: JSON.stringify(features),
//         })
//         .then(response => response.json())
//         .then(data => {
//             console.log('Prediction:', data.prediction);
//             sendResponse({prediction: data.prediction});
//         })
//         .catch((error) => {
//             console.error('Error:', error);
//             sendResponse({error: 'Prediction failed'});
//         });

//         return true; // Indicates that the response will be sent asynchronously
//     }
// });


chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    if (message.action === 'predictPhishing') {
        const features = message.data;

        fetch('http://127.0.0.1:5000/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(features),
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok ' + response.statusText);
            }
            return response.json();
        })
        .then(data => {
            console.log('Prediction:', data.prediction);
            sendResponse({prediction: data.prediction});
        })
        .catch((error) => {
            console.error('Fetch error:', error);
            sendResponse({error: 'Prediction failed'});
        });

        return true; // Indicates that the response will be sent asynchronously
    }
});
