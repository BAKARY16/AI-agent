import { useState, useRef, useEffect, useCallback } from 'react';
import { Send, Bot, User, X, Minus, MessageCircle, ChevronDown } from 'lucide-react';
import axios from 'axios';

const API_URL = 'http://localhost:8001/api';

interface WidgetMessage {
    id: string;
    role: 'user' | 'assistant';
    content: string;
    timestamp: Date;
    intent?: string;
    tools_used?: string[];
}

type WidgetState = 'hidden' | 'bubble' | 'open' | 'minimized';

// Indicateur visuel de l'intention détectée
const INTENT_BADGES: Record<string, { label: string; color: string }> = {
    demande_code: { label: 'Code', color: 'bg-purple-100 text-purple-700' },
    calcul: { label: 'Calcul', color: 'bg-blue-100 text-blue-700' },
    demande_explication: { label: 'Explication', color: 'bg-green-100 text-green-700' },
    demande_exercice: { label: 'Exercice', color: 'bg-orange-100 text-orange-700' },
    demande_resolution: { label: 'Résolution', color: 'bg-red-100 text-red-700' },
    navigation: { label: 'UVCI Info', color: 'bg-indigo-100 text-indigo-700' },
    salutation: { label: 'Bonjour', color: 'bg-gray-100 text-gray-600' },
};

const TOOL_ICONS: Record<string, string> = {
    calculator: '🔢',
    datetime: '📅',
    uvci_knowledge_base: '🏫',
    code_formatter: '💻',
};

export default function ChatWidget() {
    const [widgetState, setWidgetState] = useState<WidgetState>('bubble');
    const [messages, setMessages] = useState<WidgetMessage[]>([]);
    const [input, setInput] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const [conversationId, setConversationId] = useState<string | null>(null);
    const [unreadCount, setUnreadCount] = useState(0);
    const [isTyping, setIsTyping] = useState(false);
    const messagesEndRef = useRef<HTMLDivElement>(null);
    const inputRef = useRef<HTMLInputElement>(null);

    // Message de bienvenue
    useEffect(() => {
        const welcome: WidgetMessage = {
            id: 'widget-welcome',
            role: 'assistant',
            content: 'Bonjour ! Je suis UVCI-Agent. Posez-moi une question academique et je vous aiderai !',
            timestamp: new Date(),
        };
        setMessages([welcome]);
    }, []);

    // Scroll automatique
    useEffect(() => {
        if (widgetState === 'open') {
            messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
        }
    }, [messages, widgetState]);

    // Focus input quand ouvert
    useEffect(() => {
        if (widgetState === 'open') {
            setTimeout(() => inputRef.current?.focus(), 100);
            setUnreadCount(0);
        }
    }, [widgetState]);

    const open = useCallback(() => {
        setWidgetState('open');
        setUnreadCount(0);
    }, []);

    const close = useCallback(() => {
        setWidgetState('bubble');
    }, []);

    const minimize = useCallback(() => {
        setWidgetState('minimized');
    }, []);

    const sendMessage = useCallback(async () => {
        if (!input.trim() || isLoading) return;

        const userMsg: WidgetMessage = {
            id: `widget-user-${Date.now()}`,
            role: 'user',
            content: input.trim(),
            timestamp: new Date(),
        };

        setMessages(prev => [...prev, userMsg]);
        const sentInput = input.trim();
        setInput('');
        setIsLoading(true);
        setIsTyping(true);

        try {
            const res = await axios.post(`${API_URL}/chat`, {
                message: sentInput,
                conversation_id: conversationId || undefined,
            });

            const data = res.data;

            if (data.conversation_id && !conversationId) {
                setConversationId(data.conversation_id);
            }

            const assistantMsg: WidgetMessage = {
                id: `widget-assistant-${Date.now()}`,
                role: 'assistant',
                content: data.response,
                timestamp: new Date(),
                intent: data.intent,
                tools_used: data.tools_used,
            };

            setMessages(prev => [...prev, assistantMsg]);

            // Incrémenter les non-lus si widget minimisé ou bulle
            if (widgetState !== 'open') {
                setUnreadCount(prev => prev + 1);
            }
        } catch {
            setMessages(prev => [...prev, {
                id: `widget-error-${Date.now()}`,
                role: 'assistant',
                content: 'Erreur de connexion. Verifiez que le serveur est demarre.',
                timestamp: new Date(),
            }]);
        } finally {
            setIsLoading(false);
            setIsTyping(false);
        }
    }, [input, isLoading, conversationId, widgetState]);

    const handleKeyDown = (e: React.KeyboardEvent) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    };

    // Format du contenu (retours à la ligne)
    const formatContent = (content: string) => {
        return content.split('\n').map((line, i) => (
            <span key={i}>
                {line}
                {i < content.split('\n').length - 1 && <br />}
            </span>
        ));
    };

    return (
        <>
            {/* ======================== */}
            {/* BULLE FLOTTANTE (etat bubble) */}
            {/* ======================== */}
            {widgetState === 'bubble' && (
                <button
                    onClick={open}
                    className="fixed bottom-6 right-6 z-50 w-14 h-14 bg-gray-900 text-white rounded-full shadow-lg hover:bg-gray-800 hover:scale-105 active:scale-95 transition-all duration-200 flex items-center justify-center"
                    title="Ouvrir l'assistant UVCI-Agent"
                    aria-label="Ouvrir le chat"
                >
                    <MessageCircle className="w-6 h-6" />
                    {unreadCount > 0 && (
                        <span className="absolute -top-1 -right-1 w-5 h-5 bg-red-500 text-white text-xs rounded-full flex items-center justify-center font-bold">
                            {unreadCount > 9 ? '9+' : unreadCount}
                        </span>
                    )}
                </button>
            )}

            {/* ======================== */}
            {/* WIDGET MINIMISE */}
            {/* ======================== */}
            {widgetState === 'minimized' && (
                <button
                    onClick={open}
                    className="fixed bottom-6 right-6 z-50 bg-gray-900 text-white rounded-full shadow-lg px-4 py-2 flex items-center gap-2 hover:bg-gray-800 transition-all duration-200"
                >
                    <Bot className="w-4 h-4" />
                    <span className="text-sm font-medium">UVCI-Agent</span>
                    <ChevronDown className="w-4 h-4" />
                    {unreadCount > 0 && (
                        <span className="w-5 h-5 bg-red-500 rounded-full flex items-center justify-center text-xs font-bold">
                            {unreadCount}
                        </span>
                    )}
                </button>
            )}

            {/* ======================== */}
            {/* FENETRE DE CHAT */}
            {/* ======================== */}
            {widgetState === 'open' && (
                <div className="fixed bottom-6 right-6 z-50 flex flex-col bg-white rounded-2xl shadow-2xl border border-gray-200 overflow-hidden"
                    style={{ width: '380px', height: '560px' }}>

                    {/* En-tête */}
                    <div className="flex items-center justify-between px-4 py-3 bg-gray-900 text-white flex-shrink-0">
                        <div className="flex items-center gap-2">
                            <div className="w-8 h-8 rounded-full bg-white/20 flex items-center justify-center">
                                <Bot className="w-4 h-4 text-white" />
                            </div>
                            <div>
                                <p className="text-sm font-semibold leading-none">UVCI-Agent</p>
                                <p className="text-xs text-gray-300 mt-0.5">
                                    {isTyping ? (
                                        <span className="animate-pulse">En train d'ecrire...</span>
                                    ) : (
                                        'Assisant IA par BAKARY SINON'
                                    )}
                                </p>
                            </div>
                        </div>
                        <div className="flex items-center gap-1">
                            <button
                                onClick={minimize}
                                className="w-7 h-7 rounded-full hover:bg-white/20 flex items-center justify-center transition-colors"
                                title="Minimiser"
                            >
                                <Minus className="w-3.5 h-3.5" />
                            </button>
                            <button
                                onClick={close}
                                className="w-7 h-7 rounded-full hover:bg-white/20 flex items-center justify-center transition-colors"
                                title="Fermer"
                            >
                                <X className="w-3.5 h-3.5" />
                            </button>
                        </div>
                    </div>

                    {/* Zone de messages */}
                    <div className="flex-1 overflow-y-auto px-3 py-3 space-y-3 bg-gray-50">
                        {messages.map((msg) => (
                            <div
                                key={msg.id}
                                className={`flex gap-2 ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}
                            >
                                {/* Avatar */}
                                <div className={`
                                    flex-shrink-0 w-6 h-6 rounded-full flex items-center justify-center mt-0.5
                                    ${msg.role === 'user' ? 'bg-gray-900' : 'bg-gray-200'}
                                `}>
                                    {msg.role === 'user'
                                        ? <User className="w-3 h-3 text-white" />
                                        : <Bot className="w-3 h-3 text-gray-600" />
                                    }
                                </div>

                                {/* Bulle de message */}
                                <div className={`
                                    max-w-[78%] rounded-2xl px-3 py-2 text-sm
                                    ${msg.role === 'user'
                                        ? 'bg-gray-900 text-white rounded-tr-sm'
                                        : 'bg-white border border-gray-200 text-gray-800 rounded-tl-sm shadow-sm'
                                    }
                                `}>
                                    <p className="leading-relaxed text-xs">{formatContent(msg.content)}</p>

                                    {/* Badges métadonnées agent */}
                                    {msg.role === 'assistant' && (msg.intent || (msg.tools_used && msg.tools_used.length > 0)) && (
                                        <div className="flex flex-wrap gap-1 mt-1.5">
                                            {msg.intent && INTENT_BADGES[msg.intent] && (
                                                <span className={`text-xs px-1.5 py-0.5 rounded-full font-medium ${INTENT_BADGES[msg.intent].color}`}>
                                                    {INTENT_BADGES[msg.intent].label}
                                                </span>
                                            )}
                                            {msg.tools_used && msg.tools_used.map(tool => (
                                                <span key={tool} className="text-xs px-1.5 py-0.5 rounded-full bg-yellow-50 text-yellow-700 font-medium">
                                                    {TOOL_ICONS[tool] || '🔧'} {tool.replace('_', ' ')}
                                                </span>
                                            ))}
                                        </div>
                                    )}

                                    <p className={`text-xs mt-1 ${msg.role === 'user' ? 'text-gray-400' : 'text-gray-400'}`}>
                                        {msg.timestamp.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' })}
                                    </p>
                                </div>
                            </div>
                        ))}

                        {/* Indicateur de frappe */}
                        {isLoading && (
                            <div className="flex gap-2">
                                <div className="w-6 h-6 rounded-full bg-gray-200 flex items-center justify-center flex-shrink-0">
                                    <Bot className="w-3 h-3 text-gray-600" />
                                </div>
                                <div className="bg-white border border-gray-200 rounded-2xl rounded-tl-sm px-3 py-2 shadow-sm">
                                    <div className="flex gap-1 items-center h-4">
                                        <div className="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce" />
                                        <div className="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce [animation-delay:0.15s]" />
                                        <div className="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce [animation-delay:0.3s]" />
                                    </div>
                                </div>
                            </div>
                        )}

                        <div ref={messagesEndRef} />
                    </div>

                    {/* Suggestions rapides */}
                    {messages.length <= 1 && (
                        <div className="px-3 py-2 bg-gray-50 border-t border-gray-100 flex-shrink-0">
                            <p className="text-xs text-gray-400 mb-1.5">Suggestions rapides :</p>
                            <div className="flex flex-wrap gap-1.5">
                                {[
                                    'Explique le machine learning',
                                    'Aide-moi avec Python',
                                    'Infos sur l\'UVCI',
                                ].map(suggestion => (
                                    <button
                                        key={suggestion}
                                        onClick={() => {
                                            setInput(suggestion);
                                            setTimeout(() => inputRef.current?.focus(), 50);
                                        }}
                                        className="text-xs px-2 py-1 bg-white border border-gray-200 rounded-full text-gray-600 hover:bg-gray-100 hover:border-gray-300 transition-colors"
                                    >
                                        {suggestion}
                                    </button>
                                ))}
                            </div>
                        </div>
                    )}

                    {/* Zone de saisie */}
                    <div className="border-t border-gray-200 bg-white px-3 py-2.5 flex-shrink-0">
                        <div className="flex gap-2 items-center">
                            <input
                                ref={inputRef}
                                type="text"
                                value={input}
                                onChange={e => setInput(e.target.value)}
                                onKeyDown={handleKeyDown}
                                placeholder="Posez votre question..."
                                disabled={isLoading}
                                className="flex-1 px-3 py-2 text-sm border border-gray-300 rounded-xl focus:border-gray-700 focus:outline-none placeholder-gray-400 text-gray-800 disabled:opacity-50"
                            />
                            <button
                                onClick={sendMessage}
                                disabled={!input.trim() || isLoading}
                                className="w-8 h-8 bg-gray-900 text-white rounded-xl flex-shrink-0 hover:bg-gray-800 disabled:opacity-40 disabled:cursor-not-allowed flex items-center justify-center transition-colors"
                                title="Envoyer"
                            >
                                <Send className="w-3.5 h-3.5" />
                            </button>
                        </div>
                        <p className="text-xs text-gray-400 text-center mt-1.5">
                            UVCI-Agent — par BAKARY SINON
                        </p>
                    </div>
                </div>
            )}
        </>
    );
}
