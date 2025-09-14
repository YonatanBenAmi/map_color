import streamlit as st
import streamlit.components.v1 as components

st.title("🔍 מציאת מיקום מדויק + אבחון בעיות")

# הוספת כפתורים מרובים
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📍 GPS רגיל", type="primary"):
        location_type = "regular"
    else:
        location_type = None

with col2:
    if st.button("🎯 GPS דיוק גבוה", type="secondary"):
        location_type = "high_accuracy"
    else:
        location_type = location_type if 'location_type' in locals() else None

with col3:
    if st.button("🌐 מיקום + רשת", type="secondary"):
        location_type = "network"
    else:
        location_type = location_type if 'location_type' in locals() else None

if location_type:
    # יצירת קוד JavaScript מתקדם לאבחון
    location_js = f"""
    <script>
    let watchId = null;
    let locationAttempts = 0;
    const maxAttempts = 3;

    function updateLocationDisplay(message, type = 'info') {{
        const colors = {{
            'info': '#e3f2fd',
            'success': '#e8f5e8', 
            'error': '#ffebee',
            'warning': '#fff3e0'
        }};
        const textColors = {{
            'info': '#1976d2',
            'success': '#2e7d32',
            'error': '#c62828',
            'warning': '#f57c00'
        }};

        document.getElementById("location-result").innerHTML += `
            <div style="background-color: ${{colors[type]}}; padding: 15px; border-radius: 8px; margin: 5px 0; border-right: 4px solid ${{textColors[type]}};">
                <p style="color: ${{textColors[type]}}; margin: 0;">${{message}}</p>
            </div>
        `;
    }}

    function getDetailedLocationInfo(position, attempt) {{
        const lat = position.coords.latitude;
        const lon = position.coords.longitude;
        const accuracy = position.coords.accuracy;
        const timestamp = new Date(position.timestamp);

        // בדיקת איכות המיקום
        let qualityMsg = "";
        let qualityColor = "success";

        if (accuracy <= 5) {{
            qualityMsg = "🎯 דיוק מעולה - ברמת מטרים בודדים";
        }} else if (accuracy <= 20) {{
            qualityMsg = "✅ דיוק טוב - ברמת בניין";
        }} else if (accuracy <= 100) {{
            qualityMsg = "⚠️ דיוק בינוני - ברמת רחוב";
            qualityColor = "warning";
        }} else if (accuracy <= 1000) {{
            qualityMsg = "❌ דיוק נמוך - ברמת שכונה";
            qualityColor = "error";
        }} else {{
            qualityMsg = "🚨 דיוק גרוע מאוד - אולי בעיה טכנית";
            qualityColor = "error";
        }}

        updateLocationDisplay(`
            <strong>ניסיון #${{attempt}} - ${{qualityMsg}}</strong><br>
            📍 קואורדינטות: ${{lat.toFixed(8)}}, ${{lon.toFixed(8)}}<br>
            📏 דיוק: ${{Math.round(accuracy)}} מטרים<br>
            ⏰ זמן: ${{timestamp.toLocaleTimeString('he-IL')}}<br>
            🌐 <a href="https://www.google.com/maps?q=${{lat.toFixed(8)}},${{lon.toFixed(8)}}&z=18" target="_blank">פתח במפות גוגל</a><br>
            📋 להעתקה: ${{lat.toFixed(8)}}, ${{lon.toFixed(8)}}
        `, qualityColor);

        // אם הדיוק גרוע, נמשיך לנסות
        if (accuracy > 100 && attempt < maxAttempts) {{
            updateLocationDisplay(`🔄 הדיוק לא מספיק טוב, מנסה שוב... (${{attempt + 1}}/${{maxAttempts}})`, 'warning');
            setTimeout(() => getLocation(attempt + 1), 3000);
        }} else if (attempt >= maxAttempts && accuracy > 100) {{
            updateLocationDisplay(`⚠️ לאחר ${{maxAttempts}} ניסיונות, הדיוק עדיין לא אידיאלי. ייתכן שאתה בתוך בניין או באזור עם כיסוי GPS חלש.`, 'warning');
            showTroubleshootingTips();
        }}
    }}

    function showTroubleshootingTips() {{
        updateLocationDisplay(`
            <strong>🛠️ טיפים לפתרון בעיות:</strong><br>
            • צא החוצה לאזור פתוח (לא בתוך בניין)<br>
            • המתן 2-3 דקות בחוץ למיקום מדויק<br>
            • בדוק שה-GPS מופעל במכשיר<br>
            • נסה לכבות ולהדליק את המיקום במכשיר<br>
            • רענן את הדף ונסה שוב<br>
            • אם אתה משתמש ב-WiFi, נתק ונסה עם סלולרי
        `, 'info');
    }}

    function getLocation(attempt = 1) {{
        updateLocationDisplay(`🔍 מחפש מיקום (ניסיון #${{attempt}})...`, 'info');
        locationAttempts = attempt;

        if (navigator.geolocation) {{
            // הגדרות שונות לפי סוג הבקשה
            let options = {{}};

            if ('{location_type}' === 'regular') {{
                options = {{
                    enableHighAccuracy: false,
                    timeout: 10000,
                    maximumAge: 60000
                }};
                updateLocationDisplay('📱 משתמש ב-GPS רגיל', 'info');
            }} else if ('{location_type}' === 'high_accuracy') {{
                options = {{
                    enableHighAccuracy: true,
                    timeout: 30000,
                    maximumAge: 0
                }};
                updateLocationDisplay('🎯 משתמש בדיוק גבוה (GPS + רשת)', 'info');
            }} else if ('{location_type}' === 'network') {{
                options = {{
                    enableHighAccuracy: false,
                    timeout: 15000,
                    maximumAge: 30000
                }};
                updateLocationDisplay('🌐 משתמש במיקום רשת (WiFi + סלולרי)', 'info');
            }}

            navigator.geolocation.getCurrentPosition(
                (position) => getDetailedLocationInfo(position, attempt),
                (error) => {{
                    let errorMsg = "";
                    switch(error.code) {{
                        case error.PERMISSION_DENIED:
                            errorMsg = "🚫 נדחתה הרשאה למיקום - אפשר גישה למיקום בדפדפן";
                            break;
                        case error.POSITION_UNAVAILABLE:
                            errorMsg = "📡 מידע המיקום לא זמין - בדוק חיבור לאינטרנט ו-GPS";
                            break;
                        case error.TIMEOUT:
                            errorMsg = "⏰ זמן הבקשה פג - נסה שוב או צא החוצה";
                            break;
                        default:
                            errorMsg = `❓ שגיאה לא ידועה: ${{error.message}}`;
                            break;
                    }}
                    updateLocationDisplay(errorMsg, 'error');

                    if (attempt < maxAttempts) {{
                        updateLocationDisplay(`🔄 מנסה שוב בעוד 3 שניות... (${{attempt + 1}}/${{maxAttempts}})`, 'warning');
                        setTimeout(() => getLocation(attempt + 1), 3000);
                    }}
                }},
                options
            );
        }} else {{
            updateLocationDisplay('❌ הדפדפן לא תומך בשירותי מיקום', 'error');
        }}
    }}

    // בדיקת יכולות הדפדפן
    updateLocationDisplay(`
        <strong>🔧 מידע טכני:</strong><br>
        • דפדפן: ${{navigator.userAgent.split(' ')[0]}}<br>
        • תמיכה ב-Geolocation: ${{navigator.geolocation ? '✅ כן' : '❌ לא'}}<br>
        • Connection: ${{navigator.connection ? navigator.connection.effectiveType : 'לא ידוע'}}<br>
        • Online: ${{navigator.onLine ? '🌐 מחובר' : '📵 לא מחובר'}}
    `, 'info');

    // הפעלת חיפוש המיקום
    getLocation();
    </script>

    <div id="location-result">
        <div style="background-color: #e3f2fd; padding: 15px; border-radius: 8px; margin: 10px 0;">
            <p>🚀 מתחיל חיפוש מיקום מתקדם...</p>
        </div>
    </div>
    """

    components.html(location_js, height=600, scrolling=True)

# מידע נוסף
st.markdown("---")
st.markdown("""
### 🎯 סוגי חיפוש מיקום:

**📍 GPS רגיל**: מהיר אבל פחות מדויק, משתמש במיקום שמור אם יש

**🎯 GPS דיוק גבוה**: מדויק יותר, משתמש ב-GPS + רשת, לוקח יותר זמן

**🌐 מיקום + רשת**: משתמש ב-WiFi ומגדלי סלולר, טוב לבתים

### ❓ למה המיקום לא מדויק?

**סיבות אפשריות:**
- 🏢 אתה בתוך בניין (GPS לא חודר)
- 🌧️ מזג אוויר גרוע
- 🏙️ אזור עירוני צפוף (השתקפויות)
- 📱 בעיה במכשיר או דפדפן
- 🛰️ מעט לוויינים זמינים
""")

# כפתור איפוס
if st.button("🔄 איפוס ואבחון מחדש"):
    st.rerun()