import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
  reactCompiler: true,
  images: {
    domains: [
      'cdn.platform.openai.com', // For ChatKit assets
      'openai.com',             // Generic OpenAI domain
      // Add other domains if the AI agent returns images from specific hosts
    ],
  },
};

export default nextConfig;
