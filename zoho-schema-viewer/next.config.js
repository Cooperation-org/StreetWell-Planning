/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Removed rewrite rule - it was causing /diagrams routes to show raw markdown
  // The API route should only be accessed via /api/diagrams/[slug]
};

module.exports = nextConfig;
