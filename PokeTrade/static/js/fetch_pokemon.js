document.addEventListener('DOMContentLoaded', function() {
    const nameInput = document.getElementById('id_name');
    if (nameInput) {
        const fetchButton = document.createElement('button');
        fetchButton.type = 'button';
        fetchButton.innerText = 'Fetch from API';
        fetchButton.style.marginLeft = '10px';
        fetchButton.style.marginTop = '5px';
        nameInput.parentNode.appendChild(fetchButton);

        fetchButton.addEventListener('click', function() {
            const query = nameInput.value;
            if (!query) {
                alert('Please enter a Pokémon name first!');
                return;
            }
            fetch(`https://api.pokemontcg.io/v2/cards?q=name:${query}`)
                .then(response => response.json())
                .then(data => {
                    if (data.data && data.data.length > 0) {
                        const card = data.data[0];
                        document.getElementById('id_id').value = card.id;
                        document.getElementById('id_types').value = JSON.stringify(card.types || []);
                        document.getElementById('id_rarity').value = card.rarity || 'Unknown';
                        document.getElementById('id_image').value = card.images.large;
                    } else {
                        alert('No matching Pokémon found.');
                    }
                })
                .catch(error => {
                    console.error('Error fetching card:', error);
                    alert('Error fetching Pokémon card.');
                });
        });
    }
});
