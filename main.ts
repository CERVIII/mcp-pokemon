
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from 'zod';


const server = new McpServer({
	name: 'Pokemon Demo',
	version: '1.0.0'
});

// Tools

// Tool to fetch Pokemon info by name
server.registerTool(
	'info-pokemon',
	{
		description: 'Tool to fetch Pokemon info by name',

		inputSchema: {
			pokemon: z.string().describe('Pokemon name')
		}
	},
	async (args: any) => {
		const pokemon = String(args.pokemon ?? '').toLowerCase();
		const response = await fetch(`https://pokeapi.co/api/v2/pokemon/${pokemon}`);
		if (!response.ok) {
			return {
				content: [
					{
						type: 'text',
						text: `No se encontró información para el pokemon ${pokemon} (status ${response.status})`
					}
				]
			};
		}

		const data = await response.json();

		return {
			content: [
				{
					type: 'text',
					text: JSON.stringify(data, null, 2)
				}
			]
		};
	}
);

// Tool to list Pokemon by ability
server.registerTool(
	'list-pokemon-type',
	{
		description: 'Tool to list Pokemons that have a given type',
		inputSchema: {
			type: z.string().describe('Type name')
		}
	},
	async (args: any) => {
		const type = String(args.type ?? '').toLowerCase();
		// Use the /type/{name} endpoint which lists pokemons with that type
		const response = await fetch(`https://pokeapi.co/api/v2/type/${type}`);
		if (!response.ok) {
			return {
				content: [
					{
						type: 'text',
						text: `No se encontró la habilidad ${type} (status ${response.status})`
					}
				]
			};
		}

		const dataType = await response.json();

		return {
			content: [
				{
					type: 'text',
					text: JSON.stringify(dataType, null, 2)
				}
			]
		};
	}
);

const transport = new StdioServerTransport();

async function main() {
	await server.connect(transport);
}

main().catch((err) => {
	// Log and rethrow to ensure non-zero exit without referencing Node types
	// eslint-disable-next-line no-console
	console.error('Error al iniciar el servidor MCP:', err);
	throw err;
});
