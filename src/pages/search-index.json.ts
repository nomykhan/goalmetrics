import type { APIRoute } from 'astro';
import { searchItems } from '../lib/site';
export const GET: APIRoute = () => new Response(JSON.stringify(searchItems()), { headers: { 'Content-Type': 'application/json' } });
