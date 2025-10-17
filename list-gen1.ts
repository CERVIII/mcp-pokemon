// Script para generar el listado de Pokémon de primera generación con precios e inventario

async function getGen1PokemonWithPrices() {
    try {
        const response = await fetch('https://pokeapi.co/api/v2/generation/1');
        
        if (!response.ok) {
            throw new Error(`Error al consultar la API: ${response.status}`);
        }

        const data = await response.json();
        
        console.log('=== GENERANDO INVENTARIO DE POKÉMON DE PRIMERA GENERACIÓN ===\n');
        
        // Estados posibles
        const estados = ['disponible', 'vendido', 'reservado'];
        
        // Generar el listado con precios aleatorios e información de inventario
        const pokemonList = data.pokemon_species.map((pokemon: any) => {
            const id = parseInt(pokemon.url.split('/').filter(Boolean).pop());
            
            // Generar precio basado en rareza (pokémon legendarios más caros)
            const isLegendary = id >= 144 && id <= 151;
            const isStarter = [1, 4, 7].includes(id);
            const isPikachu = id === 25;
            
            let basePrice = 50;
            if (isLegendary) basePrice = 500;
            else if (isStarter) basePrice = 200;
            else if (isPikachu) basePrice = 150;
            
            const precio = basePrice + Math.floor(Math.random() * 100);
            
            // Cantidad disponible (aleatorio entre 0 y 10)
            const cantidadTotal = Math.floor(Math.random() * 11) + 5; // Entre 5 y 15
            const cantidadVendidos = Math.floor(Math.random() * (cantidadTotal / 2));
            const cantidadDisponibles = cantidadTotal - cantidadVendidos;
            
            // Estado
            let estado: string;
            if (cantidadDisponibles === 0) {
                estado = 'vendido';
            } else if (cantidadDisponibles <= 2) {
                estado = 'reservado';
            } else {
                estado = 'disponible';
            }
            
            const enVenta = cantidadDisponibles > 0;
            
            return {
                numero: id,
                nombre: pokemon.name,
                precio: precio,
                enVenta: enVenta,
                estado: estado,
                inventario: {
                    total: cantidadTotal,
                    disponibles: cantidadDisponibles,
                    vendidos: cantidadVendidos
                }
            };
        }).sort((a: any, b: any) => a.numero - b.numero);
        
        // Mostrar algunos ejemplos
        console.log('Ejemplos del inventario generado:\n');
        pokemonList.slice(0, 5).forEach((pokemon: any) => {
            console.log(`#${pokemon.numero.toString().padStart(3, '0')} - ${pokemon.nombre}`);
            console.log(`  Precio: $${pokemon.precio}`);
            console.log(`  Estado: ${pokemon.estado} (${pokemon.enVenta ? 'En venta' : 'Agotado'})`);
            console.log(`  Stock: ${pokemon.inventario.disponibles}/${pokemon.inventario.total} disponibles, ${pokemon.inventario.vendidos} vendidos\n`);
        });
        
        // Guardar en JSON
        const fs = await import('fs');
        fs.writeFileSync(
            'pokemon-gen1.json',
            JSON.stringify(pokemonList, null, 2),
            'utf-8'
        );
        
        // Estadísticas generales
        const totalDisponibles = pokemonList.filter((p: any) => p.enVenta).length;
        const totalVendidos = pokemonList.filter((p: any) => p.estado === 'vendido').length;
        
        console.log('\n=== ESTADÍSTICAS ===');
        console.log(`Total de especies: ${pokemonList.length}`);
        console.log(`Especies disponibles: ${totalDisponibles}`);
        console.log(`Especies agotadas: ${totalVendidos}`);
        console.log(`\n✅ Inventario guardado en pokemon-gen1.json`);
        
    } catch (error) {
        console.error('Error:', error);
    }
}

getGen1PokemonWithPrices();
