// document.getElementById('checkUrlButton').addEventListener('click', () => {
//     chrome.runtime.sendMessage({action: 'predictPhishing'}, (response) => {
//         if (response.error) {
//             alert('Error: ' + response.error);
//         } else {
//             alert('Prediction: ' + (response.prediction ? 'Phishing' : 'Safe'));
//         }
//     });
// });

// code added to integrate the ML model and chrome extension

// // popup.js
// document.getElementById('checkUrlButton').addEventListener('click', () => {
//     // Example URL data; you need to replace this with actual URL data extraction logic
//     const urlData = {
//         length_url: 60,
//         length_hostname: 20,
//         ip: 0,
//         nb_dots: 3,
//         nb_hyphens: 1,
//         // ... other necessary features
//     };

//     chrome.runtime.sendMessage({action: 'predictPhishing', data: urlData}, (response) => {
//         if (response.error) {
//             document.getElementById('result').textContent = 'Error: ' + response.error;
//         } else {
//             const prediction = response.prediction ? 'Phishing' : 'Safe';
//             document.getElementById('result').textContent = 'Prediction: ' + prediction;
//         }
//     });
// });

document.getElementById('check-url').addEventListener('click', () => {
    const url = document.getElementById('url-input').value;

    // Helper function to count occurrences of a character in a string
    function countOccurrences(str, char) {
        const escapedChar = char.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); // Escape special characters
        return (str.match(new RegExp(escapedChar, "g")) || []).length;
    }


    let hostname, pathname, search;

    try {
        const urlObj = new URL(url);
        hostname = urlObj.hostname;
        pathname = urlObj.pathname;
        search = urlObj.search;
    } catch (error) {
        document.getElementById('result').textContent = 'Invalid URL';
        return;
    }

    // Extract features from the URL
    const features = {
        length_url: url.length,
        length_hostname: hostname.length,
        ip: /\d+\.\d+\.\d+\.\d+/.test(url) ? 1 : 0,
        nb_dots: countOccurrences(url, '.'),
        nb_hyphens: countOccurrences(url, '-'),
        nb_at: countOccurrences(url, '@'),
        nb_qm: countOccurrences(url, '?'),
        nb_and: countOccurrences(url, '&'),
        nb_eq: countOccurrences(url, '='),
        nb_underscore: countOccurrences(url, '_'),
        nb_tilde: countOccurrences(url, '~'),
        nb_percent: countOccurrences(url, '%'),
        nb_slash: countOccurrences(url, '/'),
        nb_star: countOccurrences(url, '*'),
        nb_colon: countOccurrences(url, ':'),
        nb_comma: countOccurrences(url, ','),
        nb_semicolumn: countOccurrences(url, ';'),
        nb_dollar: countOccurrences(url, '$'),
        nb_space: countOccurrences(url, ' '),
        nb_www: countOccurrences(url, 'www'),
        nb_com: countOccurrences(url, '.com'),
        nb_dslash: countOccurrences(url, '\\'),
        length_path: new URL(url).pathname.length,
        length_query: new URL(url).search.length,
        nb_digits: (url.match(/\d/g) || []).length,
        ratio_digits_url: (url.match(/\d/g) || []).length / url.length,
        ratio_digits_host: (hostname.match(/\d/g) || []).length / hostname.length,
        suspicious_tld: ['.zip', '.cr', '.tk', '.gq', '.ml', '.ga', '.cf'].some(tld => url.endsWith(tld)) ? 1 : 0,
        nb_redirection: countOccurrences(url, '//') - 1,
        nb_https_token: countOccurrences(url, 'https')
    };

    chrome.runtime.sendMessage({ action: 'predictPhishing', data: features }, response => {
        if (response.prediction !== undefined) {
            document.getElementById('result').textContent = 'Prediction: ' + response.prediction + '(Phishing)';
        } else {
            document.getElementById('result').textContent = 'Error: ' + response.error;
        }
    });
});
