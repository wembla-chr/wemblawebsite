export async function onRequestPost(context) {
    const { request, env } = context;

    try {
        const body = await request.clone().json();

        // 🌍 Capture visitor IP and geolocation from Cloudflare headers
        const clientIP = request.headers.get('CF-Connecting-IP') || request.headers.get('X-Forwarded-For') || 'unknown';
        const cf = request.cf || {};
        body.visitor = {
            ip: clientIP,
            country: cf.country || null,
            city: cf.city || null,
            region: cf.region || null,
            timezone: cf.timezone || null,
            continent: cf.continent || null,
        };

        // 🔒 The URL and API Key are now read from Cloudflare Environment Variables
        const webhookUrl = env.N8N_WEBHOOK_URL;
        const apiKey = env.N8N_API_KEY;

        if (!webhookUrl || !apiKey) {
            console.error("Missing environment variables: N8N_WEBHOOK_URL or N8N_API_KEY");
            return new Response(JSON.stringify({ success: false, error: "Server Configuration Error" }), {
                status: 500,
                headers: { 'Content-Type': 'application/json' }
            });
        }

        const response = await fetch(webhookUrl, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-API-Key': apiKey
            },
            body: JSON.stringify(body)
        });

        if (response.ok) {
            return new Response(JSON.stringify({ success: true, message: "Request sent successfully." }), {
                status: 200,
                headers: { 'Content-Type': 'application/json' }
            });
        } else {
            return new Response(JSON.stringify({ success: false, error: "Failed to send request." }), {
                status: response.status,
                headers: { 'Content-Type': 'application/json' }
            });
        }
    } catch (error) {
        return new Response(JSON.stringify({ success: false, error: "Invalid request format or internal server error." }), {
            status: 500,
            headers: { 'Content-Type': 'application/json' }
        });
    }
}
