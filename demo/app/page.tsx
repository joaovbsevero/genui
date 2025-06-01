"use client";

import { Mail, ExternalLink } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import WidgetEmbed from "@/components/ui/generatable";

export default function Component() {
    const projects = [
        {
            title: "Neural Network Visualizer",
            description:
                "Interactive tool for visualizing deep learning architectures",
            tech: ["React", "D3.js", "TensorFlow"],
            link: "#",
        },
        {
            title: "Minimal Task Manager",
            description: "Clean and efficient productivity application",
            tech: ["Next.js", "TypeScript", "Tailwind"],
            link: "#",
        },
        {
            title: "Data Analytics Dashboard",
            description: "Real-time analytics with beautiful visualizations",
            tech: ["React", "Chart.js", "Node.js"],
            link: "#",
        },
    ];

    // Example context for the widget
    const currentUser = {
        identifier: "demo@example.com",
    };
    const featureFlags = { demoMode: true };

    return (
        <div className="min-h-screen bg-black text-white">
            {/* Navigation */}
            <nav className="fixed top-0 w-full z-50 bg-black/80 backdrop-blur-sm border-b border-gray-800">
                <div className="max-w-6xl mx-auto px-6 py-4">
                    <div className="flex justify-between items-center">
                        <div className="text-xl font-light tracking-wider">
                            Portfolio
                        </div>
                        <div className="hidden md:flex space-x-8">
                            <a
                                href="#about"
                                className="text-gray-400 hover:text-white transition-colors"
                            >
                                About
                            </a>
                            <a
                                href="#work"
                                className="text-gray-400 hover:text-white transition-colors"
                            >
                                Work
                            </a>
                            <a
                                href="#contact"
                                className="text-gray-400 hover:text-white transition-colors"
                            >
                                Contact
                            </a>
                        </div>
                    </div>
                </div>
            </nav>

            {/* About Section */}
            <section id="about" className="py-20 px-6">
                <div className="max-w-6xl mx-auto">
                    <div className="grid md:grid-cols-2 gap-16 items-center">
                        <div>
                            <h2 className="text-4xl font-thin mb-6">About</h2>
                            <p className="text-gray-400 text-lg leading-relaxed mb-6">
                                I'm a full-stack developer with a passion for
                                creating elegant solutions to complex problems.
                                With over 5 years of experience, I specialize in
                                modern web technologies and user-centered
                                design.
                            </p>
                            <p className="text-gray-400 text-lg leading-relaxed">
                                When I'm not coding, you'll find me exploring
                                new technologies, contributing to open source
                                projects, or enjoying a good cup of coffee.
                            </p>
                        </div>
                        <div className="relative">
                            <div className="w-full h-96 bg-gradient-to-br from-gray-800 to-gray-900 rounded-lg"></div>
                            <div className="absolute inset-0 bg-gradient-to-br from-transparent to-black/20 rounded-lg"></div>
                        </div>
                    </div>
                </div>
            </section>

            {/* Widget Section */}
            <section id="widget" className="py-20 px-6 bg-gray-900/50">
                <div className="max-w-6xl mx-auto text-center">
                    <h2 className="text-4xl font-thin mb-8">
                        Live Demo Widget
                    </h2>
                    <div className="flex justify-center">
                        <WidgetEmbed
                            locale="en"
                            src="http://localhost:5000/api/generate"
                            user={currentUser}
                            theme="dark"
                            experimentFlags={featureFlags}
                        />
                    </div>
                </div>
            </section>

            {/* Work Section */}
            <section id="work" className="py-20 px-6">
                <div className="max-w-6xl mx-auto">
                    <h2 className="text-4xl font-thin mb-16 text-center">
                        Selected Work
                    </h2>
                    <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
                        {projects.map((project, index) => (
                            <Card
                                key={index}
                                className="bg-gray-900/50 border-gray-800 hover:border-gray-600 transition-all duration-300 group cursor-pointer"
                            >
                                <div className="p-6">
                                    <div className="h-48 bg-gradient-to-br from-gray-700 to-gray-800 rounded-lg mb-6 group-hover:from-gray-600 group-hover:to-gray-700 transition-all duration-300"></div>
                                    <h3 className="text-xl font-light mb-3">
                                        {project.title}
                                    </h3>
                                    <p className="text-gray-400 text-sm mb-4">
                                        {project.description}
                                    </p>
                                    <div className="flex flex-wrap gap-2 mb-4">
                                        {project.tech.map((tech, techIndex) => (
                                            <span
                                                key={techIndex}
                                                className="text-xs px-2 py-1 bg-gray-800 text-gray-300 rounded"
                                            >
                                                {tech}
                                            </span>
                                        ))}
                                    </div>
                                    <div className="flex items-center text-gray-400 group-hover:text-white transition-colors">
                                        <span className="text-sm">
                                            View Project
                                        </span>
                                        <ExternalLink className="ml-2 h-4 w-4" />
                                    </div>
                                </div>
                            </Card>
                        ))}
                    </div>
                </div>
            </section>

            {/* Contact Section */}
            <section id="contact" className="py-20 px-6">
                <div className="max-w-4xl mx-auto text-center">
                    <h2 className="text-4xl font-thin mb-8">Let's Connect</h2>
                    <p className="text-gray-400 text-lg mb-12 max-w-2xl mx-auto">
                        I'm always interested in new opportunities and
                        collaborations. Feel free to reach out if you'd like to
                        work together.
                    </p>
                    <div className="flex justify-center space-x-8">
                        <Button
                            variant="ghost"
                            size="lg"
                            className="text-gray-400 hover:text-white hover:bg-gray-900"
                        >
                            <Mail className="mr-2 h-5 w-5" />
                            Email
                        </Button>
                        <Button
                            variant="ghost"
                            size="lg"
                            className="text-gray-400 hover:text-white hover:bg-gray-900"
                        >
                            <svg
                                role="img"
                                fill="currentColor"
                                viewBox="0 0 24 24"
                            >
                                <path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" />
                            </svg>
                            GitHub
                        </Button>
                        <Button
                            variant="ghost"
                            size="lg"
                            className="text-gray-400 hover:text-white hover:bg-gray-900"
                        >
                            <svg
                                role="img"
                                viewBox="0 0 24 24"
                                fill="currentColor"
                            >
                                <path d="M5.438 5.906v8.438c0 2.06 1.69 3.75 3.75 3.75h5.625c2.06 0 3.75-1.69 3.75-3.75V9.656a2.827 2.827 0 0 0-2.813-2.812 2.8 2.8 0 0 0-1.875.737A2.8 2.8 0 0 0 12 6.844a2.827 2.827 0 0 0-2.812 2.812v4.688h1.875V9.656c0-.529.408-.937.937-.937s.938.408.938.937v4.688h1.875V9.656c0-.529.408-.937.937-.937s.938.408.938.937v4.688a1.86 1.86 0 0 1-1.875 1.875H9.188a1.86 1.86 0 0 1-1.875-1.875V5.906ZM12 0C5.384 0 0 5.384 0 12s5.384 12 12 12 12-5.384 12-12S18.616 0 12 0m0 1.875A10.11 10.11 0 0 1 22.125 12 10.11 10.11 0 0 1 12 22.125 10.11 10.11 0 0 1 1.875 12 10.11 10.11 0 0 1 12 1.875" />
                            </svg>
                            LinkedIn
                        </Button>
                    </div>
                </div>
            </section>

            {/* Footer */}
            <footer className="border-t border-gray-800 py-8 px-6">
                <div className="max-w-6xl mx-auto text-center">
                    <p className="text-gray-500 text-sm">
                        © 2024 Crafted with precision and care.
                    </p>
                </div>
            </footer>
        </div>
    );
}
