import { useState, useRef, useEffect } from 'react';
import { Send, Bot, User } from 'lucide-react';
import axios from 'axios';
import Logo from './logo.png';
import ChatWidget from './components/ChatWidget';

const API_URL = 'http://localhost:8001/api';

interface Message {
    id: string;
    role: 'user' | 'assistant';
    content: string;
    timestamp: Date;
    model_used?: string;
    intent?: string;
    complexity?: string;
    tools_used?: string[];
}

function App() {
    const [messages, setMessages] = useState<Message[]>([]);
    const [input, setInput] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const [conversationId, setConversationId] = useState<string | null>(null);
    const messagesEndRef = useRef<HTMLDivElement>(null);

    useEffect(() => {
        const welcome: Message = {
            id: 'welcome',
            role: 'assistant',
            content: `Bonjour ! Je suis UVCI-Agent, le premier agent d'intelligence artificielle autonome de l'UVCI.

Developpe par BAKARY SINON dans le cadre de sa recherche sur la conception d'un agent IA autonome pour l'UVCI.

Architecture 5 modules actifs :
- Module NLP : analyse vos intentions en temps reel
- Moteur de Raisonnement : planifie les reponses (Chain-of-Thought)
- Memoire Contextuelle : retient notre conversation
- Interface d'Execution : utilise des outils (calculatrice, base UVCI...)
- Formation Continue : s'ameliore avec vos retours

Posez-moi n'importe quelle question academique, je raisonne de maniere autonome !`,
            timestamp: new Date(),
        };
        setMessages([welcome]);
    }, []);

    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages]);

    const sendMessage = async () => {
        if (!input.trim() || isLoading) return;

        const userMsg: Message = {
            id: `user-${Date.now()}`,
            role: 'user',
            content: input.trim(),
            timestamp: new Date(),
        };

        setMessages(prev => [...prev, userMsg]);
        const sentInput = input.trim();
        setInput('');
        setIsLoading(true);

        try {
            const response = await axios.post(`${API_URL}/chat`, {
                message: sentInput,
                conversation_id: conversationId || undefined,
            });

            const data = response.data;

            if (data.conversation_id && !conversationId) {
                setConversationId(data.conversation_id);
            }

            const assistantMsg: Message = {
                id: `assistant-${Date.now()}`,
                role: 'assistant',
                content: data.response,
                timestamp: new Date(),
                model_used: data.model_used,
                intent: data.intent,
                complexity: data.complexity,
                tools_used: data.tools_used,
            };

            setMessages(prev => [...prev, assistantMsg]);
        } catch (error) {
            console.error('Erreur:', error);
            setMessages(prev => [...prev, {
                id: `error-${Date.now()}`,
                role: 'assistant',
                content: "Erreur de connexion. Verifiez que l'API est demarre sur le port 8001.",
                timestamp: new Date(),
            }]);
        } finally {
            setIsLoading(false);
        }
    };

    const COMPLEXITY_COLORS: Record<string, string> = {
        simple: 'bg-green-100 text-green-700',
        medium: 'bg-blue-100 text-blue-700',
        complex: 'bg-purple-100 text-purple-700',
    };

    return (
        <div className="h-screen flex flex-col bg-white">
            {/* Header */}
            <header className="border-b border-gray-200 bg-white px-6 py-3 flex-shrink-0">
                <div className="max-w-4xl mx-auto flex items-center justify-between">
                    <div className="flex items-center gap-3">
                        <img src={Logo} alt="UVCI Logo" className="h-10 w-auto" />
                        <div>
                            <h1 className="text-xl font-semibold text-gray-900">UVCI-Agent</h1>
                            <p className="text-xs text-gray-500">
                                Agent IA Autonome — Developpe par BAKARY SINON | Fablab UVCI
                            </p>
                        </div>
                    </div>
                    <div className="hidden md:flex items-center gap-2">
                        <span className="text-xs px-2 py-1 bg-gray-100 rounded-full text-gray-500">
                            Architecture 5 modules
                        </span>
                        <span className={`text-xs px-2 py-1 rounded-full ${
                            conversationId
                                ? 'bg-green-100 text-green-700'
                                : 'bg-gray-100 text-gray-500'
                        }`}>
                            {conversationId ? 'Memoire active' : 'Nouvelle session'}
                        </span>
                    </div>
                </div>
            </header>

            {/* Zone de messages */}
            <div className="flex-1 overflow-y-auto">
                <div className="max-w-4xl mx-auto px-6 py-8 space-y-6">
                    {messages.map((msg) => (
                        <div
                            key={msg.id}
                            className={`flex gap-4 ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}
                        >
                            {/* Avatar */}
                            <div className={`
                                flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center
                                ${msg.role === 'user' ? 'bg-gray-900' : 'bg-gray-100'}
                            `}>
                                {msg.role === 'user'
                                    ? <User className="w-4 h-4 text-white" />
                                    : <Bot className="w-4 h-4 text-gray-700" />
                                }
                            </div>

                            {/* Contenu du message */}
                            <div className={`flex-1 ${msg.role === 'user' ? 'flex justify-end' : 'flex justify-start'}`}>
                                <div className={`
                                    max-w-2xl rounded-xl px-4 py-3
                                    ${msg.role === 'user'
                                        ? 'bg-gray-900 text-white'
                                        : 'bg-white border border-gray-200 text-gray-900'
                                    }
                                `}>
                                    <p className="text-sm leading-relaxed whitespace-pre-wrap">
                                        {msg.content}
                                    </p>

                                    {/* Badges metadonnees agent */}
                                    {msg.role === 'assistant' && (
                                        msg.complexity || (msg.tools_used && msg.tools_used.length > 0)
                                    ) && (
                                        <div className="flex flex-wrap gap-1.5 mt-2 pt-2 border-t border-gray-100">
                                            {msg.complexity && COMPLEXITY_COLORS[msg.complexity] && (
                                                <span className={`text-xs px-2 py-0.5 rounded-full font-medium ${COMPLEXITY_COLORS[msg.complexity]}`}>
                                                    {msg.complexity}
                                                </span>
                                            )}
                                            {msg.tools_used && msg.tools_used.map(tool => (
                                                <span
                                                    key={tool}
                                                    className="text-xs px-2 py-0.5 rounded-full bg-amber-100 text-amber-700 font-medium"
                                                >
                                                    Outil: {tool.replace(/_/g, ' ')}
                                                </span>
                                            ))}
                                            {msg.model_used && (
                                                <span className="text-xs px-2 py-0.5 rounded-full bg-gray-100 text-gray-500">
                                                    {msg.model_used.split('-').slice(0, 2).join('-')}
                                                </span>
                                            )}
                                        </div>
                                    )}

                                    <p className="text-xs text-gray-400 mt-2">
                                        {msg.timestamp.toLocaleTimeString('fr-FR', {
                                            hour: '2-digit',
                                            minute: '2-digit',
                                        })}
                                    </p>
                                </div>
                            </div>
                        </div>
                    ))}

                    {/* Indicateur de chargement */}
                    {isLoading && (
                        <div className="flex gap-4">
                            <div className="w-8 h-8 rounded-full bg-gray-100 flex items-center justify-center flex-shrink-0">
                                <Bot className="w-4 h-4 text-gray-700" />
                            </div>
                            <div className="bg-white border border-gray-200 rounded-xl px-4 py-3">
                                <div className="flex gap-1 items-center h-5">
                                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" />
                                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce [animation-delay:0.15s]" />
                                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce [animation-delay:0.3s]" />
                                    <span className="text-xs text-gray-400 ml-2">Analyse en cours...</span>
                                </div>
                            </div>
                        </div>
                    )}

                    <div ref={messagesEndRef} />
                </div>
            </div>

            {/* Zone de saisie */}
            <div className="border-t border-gray-200 bg-white px-6 py-4 flex-shrink-0">
                <div className="max-w-4xl mx-auto flex gap-3">
                    <input
                        type="text"
                        value={input}
                        onChange={e => setInput(e.target.value)}
                        onKeyDown={e => e.key === 'Enter' && sendMessage()}
                        placeholder="Posez votre question academique..."
                        disabled={isLoading}
                        className="flex-1 px-4 py-2.5 border border-gray-300 rounded-xl focus:border-gray-700 focus:outline-none text-sm text-gray-900 placeholder-gray-400 disabled:opacity-50"
                    />
                    <button
                        onClick={sendMessage}
                        disabled={!input.trim() || isLoading}
                        className="px-4 py-2.5 bg-gray-900 text-white rounded-xl hover:bg-gray-800 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center transition-colors"
                    >
                        <Send className="w-4 h-4" />
                    </button>
                </div>
            </div>

            {/* ====================================== */}
            {/* WIDGET FLOTTANT - Suit l'utilisateur   */}
            {/* sur toutes les pages de l'application  */}
            {/* ====================================== */}
            <ChatWidget />
        </div>
    );
}

export default App;
