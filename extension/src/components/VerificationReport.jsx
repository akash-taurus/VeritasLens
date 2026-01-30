import React from 'react';

export default function VerificationReport({ result, preview }) {
    if (!result) return null;

    const { final_score, trust_level, analysis, findings } = result;

    // Determine color scheme based on score
    const getScoreColor = (score) => {
        if (score >= 70) return 'text-green-600 bg-green-50 border-green-200';
        if (score >= 40) return 'text-yellow-600 bg-yellow-50 border-yellow-200';
        return 'text-red-600 bg-red-50 border-red-200';
    };

    const getScoreIcon = (score) => {
        if (score >= 70) return '✓';
        if (score >= 40) return '⚠';
        return '✗';
    };

    const getProgressColor = (score) => {
        if (score >= 70) return 'bg-gradient-to-r from-green-400 to-emerald-500';
        if (score >= 40) return 'bg-gradient-to-r from-yellow-400 to-orange-500';
        return 'bg-gradient-to-r from-red-400 to-rose-500';
    };

    return (
        <div className="space-y-6">
            {/* Preview Image */}
            {preview && (
                <div className="relative">
                    <img
                        src={preview}
                        alt="Analyzed"
                        className="w-full rounded-lg shadow-md"
                    />
                </div>
            )}

            {/* Trust Score Circle */}
            <div className="text-center py-6 bg-gradient-to-br from-gray-50 to-gray-100 rounded-xl">
                <div className="flex items-center justify-center mb-4">
                    <div className="relative w-32 h-32">
                        {/* Background circle */}
                        <svg className="w-32 h-32 transform -rotate-90">
                            <circle
                                cx="64"
                                cy="64"
                                r="56"
                                stroke="#e5e7eb"
                                strokeWidth="12"
                                fill="none"
                            />
                            {/* Progress circle */}
                            <circle
                                cx="64"
                                cy="64"
                                r="56"
                                stroke="url(#scoreGradient)"
                                strokeWidth="12"
                                fill="none"
                                strokeDasharray={`${(final_score / 100) * 2 * Math.PI * 56} ${2 * Math.PI * 56}`}
                                className="transition-all duration-1000 ease-out"
                            />
                            <defs>
                                <linearGradient id="scoreGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                                    <stop offset="0%" stopColor={final_score >= 70 ? '#22c55e' : final_score >= 40 ? '#f59e0b' : '#ef4444'} />
                                    <stop offset="100%" stopColor={final_score >= 70 ? '#16a34a' : final_score >= 40 ? '#d97706' : '#dc2626'} />
                                </linearGradient>
                            </defs>
                        </svg>
                        {/* Score text */}
                        <div className="absolute inset-0 flex items-center justify-center">
                            <div className="text-center">
                                <div className="text-3xl font-bold text-gray-800">{Math.round(final_score)}</div>
                                <div className="text-xs text-gray-500">out of 100</div>
                            </div>
                        </div>
                    </div>
                </div>

                <h3 className="text-lg font-bold text-gray-800 mb-1">
                    {getScoreIcon(final_score)} {trust_level}
                </h3>
                <p className="text-sm text-gray-600">
                    Credibility Score: {final_score.toFixed(1)}%
                </p>
            </div>

            {/* Analysis Breakdown */}
            <div className="space-y-3">
                <h4 className="font-semibold text-gray-800 text-sm flex items-center gap-2">
                    <span>📊</span> Analysis Breakdown
                </h4>

                {/* Metadata Analysis */}
                <div className="bg-blue-50 border border-blue-100 rounded-lg p-3">
                    <div className="flex items-center justify-between mb-2">
                        <span className="text-sm font-medium text-blue-900">
                            📋 Metadata Analysis
                        </span>
                        <span className="text-sm font-bold text-blue-700">
                            {analysis.metadata.score.toFixed(1)}
                        </span>
                    </div>
                    <div className="w-full bg-blue-200 rounded-full h-2 mb-2">
                        <div
                            className="bg-blue-600 h-2 rounded-full transition-all duration-500"
                            style={{ width: `${analysis.metadata.score}%` }}
                        ></div>
                    </div>
                    <ul className="text-xs text-blue-800 space-y-1">
                        {analysis.metadata.findings.map((finding, idx) => (
                            <li key={idx}>• {finding}</li>
                        ))}
                    </ul>
                </div>

                {/* Frequency Analysis */}
                <div className="bg-purple-50 border border-purple-100 rounded-lg p-3">
                    <div className="flex items-center justify-between mb-2">
                        <span className="text-sm font-medium text-purple-900">
                            📊 Frequency Analysis
                        </span>
                        <span className="text-sm font-bold text-purple-700">
                            {analysis.frequency.score.toFixed(1)}
                        </span>
                    </div>
                    <div className="w-full bg-purple-200 rounded-full h-2 mb-2">
                        <div
                            className="bg-purple-600 h-2 rounded-full transition-all duration-500"
                            style={{ width: `${analysis.frequency.score}%` }}
                        ></div>
                    </div>
                    <ul className="text-xs text-purple-800 space-y-1">
                        {analysis.frequency.findings.map((finding, idx) => (
                            <li key={idx}>• {finding}</li>
                        ))}
                    </ul>
                </div>

                {/* ML Analysis */}
                <div className="bg-pink-50 border border-pink-100 rounded-lg p-3">
                    <div className="flex items-center justify-between mb-2">
                        <span className="text-sm font-medium text-pink-900">
                            🤖 ML Model Analysis
                        </span>
                        <span className="text-sm font-bold text-pink-700">
                            {analysis.ml.score.toFixed(1)}
                        </span>
                    </div>
                    <div className="w-full bg-pink-200 rounded-full h-2 mb-2">
                        <div
                            className="bg-pink-600 h-2 rounded-full transition-all duration-500"
                            style={{ width: `${analysis.ml.score}%` }}
                        ></div>
                    </div>
                    <ul className="text-xs text-pink-800 space-y-1">
                        {analysis.ml.findings.map((finding, idx) => (
                            <li key={idx}>• {finding}</li>
                        ))}
                    </ul>
                </div>
            </div>

            {/* Key Findings */}
            <div className={`border-2 rounded-lg p-4 ${getScoreColor(final_score)}`}>
                <h4 className="font-semibold text-sm mb-3 flex items-center gap-2">
                    <span>🔍</span> Key Findings
                </h4>
                <ul className="space-y-2 text-sm">
                    {findings.map((finding, idx) => (
                        <li key={idx} className="flex items-start gap-2">
                            <span className="flex-shrink-0 mt-0.5">
                                {finding.startsWith('✓') ? '✓' : '⚠'}
                            </span>
                            <span>{finding.replace(/^[✓⚠]\s*/, '')}</span>
                        </li>
                    ))}
                </ul>
            </div>

            {/* Recommendation */}
            <div className="bg-gray-50 border border-gray-200 rounded-lg p-4">
                <h4 className="font-semibold text-sm text-gray-800 mb-2">
                    💡 Recommendation
                </h4>
                <p className="text-sm text-gray-700">
                    {final_score >= 70
                        ? 'This image appears to be authentic based on our multi-modal analysis. However, always verify critical content through additional sources.'
                        : final_score >= 40
                            ? 'This image shows mixed signals. We recommend manual review and verification through additional sources before drawing conclusions.'
                            : 'This image shows multiple indicators of AI generation or manipulation. Exercise caution and verify through alternative sources.'}
                </p>
            </div>
        </div>
    );
}
