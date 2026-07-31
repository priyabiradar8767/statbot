import { createClient } from '@insforge/sdk';

const baseUrl = process.env.NEXT_PUBLIC_INSFORGE_URL || 'https://zwsz8d7v.us-east.insforge.app';
const anonKey = process.env.NEXT_PUBLIC_INSFORGE_ANON_KEY || 'anon_039f9c4fd89cdd428f4335a3748e1c66ec695cbb569679cd56f12e01646aeca1';

export const insforge = createClient({
  baseUrl,
  anonKey,
});
