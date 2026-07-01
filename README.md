# Healthcare Incident Tracker

A Flask-based web application for tracking and mapping healthcare incidents. This application allows users to report healthcare-related incidents with location data, making it easy to visualize and analyze incident patterns.

## Features

- **Incident Reporting**: Submit healthcare incidents with descriptions and location details
- **Location Tracking**: Capture latitude/longitude coordinates for each incident
- **Address Details**: Store full address information including street, city, province, and postal code
- **RESTful API**: Access incident data programmatically via JSON endpoints
- **SQLite Database**: Lightweight database storage with SQLAlchemy ORM
- **Automatic Timestamping**: Each incident is automatically timestamped upon creation
- **Responsive Design**: Works on desktop and mobile devices

## Tech Stack

- **Backend**: Flask (Python 3.7+)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: Flask templates (HTML/CSS)
- **API**: RESTful JSON endpoints

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd healthcare-incident-tracker
```

2. Install required dependencies:
```bash
pip install flask flask-sqlalchemy
```

3. Create the required directories:
```bash
mkdir -p static/uploads
```

4. Run the application:
```bash
python app.py
```

The application will start on `http://localhost:5001`

## Database Schema

### HealthcareIncident Model

| Field | Type | Description |
|-------|------|-------------|
| `id` | Integer | Primary key, auto-incrementing |
| `description` | String(500) | Incident description (required) |
| `address` | String(255) | Street address |
| `city` | String(100) | City name |
| `province` | String(100) | Province/State |
| `postal_code` | String(20) | Postal/ZIP code |
| `latitude` | Float | Geographic latitude (required) |
| `longitude` | Float | Geographic longitude (required) |
| `timestamp` | DateTime | UTC timestamp, auto-generated |

## API Endpoints

### GET `/api/incidents`
Returns all incidents in JSON format.

**Response Example:**
```json
[
  {
    "id": 1,
    "description": "Patient fall in parking lot",
    "address": "123 Main St",
    "city": "Toronto",
    "province": "ON",
    "postal_code": "M5V 2H1",
    "latitude": 43.6532,
    "longitude": -79.3832,
    "timestamp": "2024-01-15T14:30:00"
  }
]
```

## Usage

### Web Interface

1. Navigate to `http://localhost:5001` in your browser
2. Fill in the incident report form:
   - Description (required)
   - Address details
   - Latitude/Longitude coordinates
3. Submit the form to add the incident
4. View all incidents on the main page, sorted by latest first

### API Integration

You can integrate with the API endpoints to programmatically access incident data:

```python
import requests

# Fetch all incidents
response = requests.get('http://localhost:5001/api/incidents')
incidents = response.json()
```

## Configuration

### Server Settings
- **Port**: 5001 (configurable in `app.run()`)
- **Debug Mode**: Enabled by default
- **Upload Limit**: 16MB (currently disabled)

### Database
- **File**: `healthcare_tracker.db`
- **Engine**: SQLite
- **Location**: Project root directory

## Important Notes

- **Image Upload**: The image upload feature has been commented out in this version
- **Production Use**: Debug mode is enabled. Disable before deploying to production:
  ```python
  app.run(debug=False, port=5001)
  ```
- **Data Validation**: Latitude and longitude are required and must be valid floats

## Future Enhancements

Potential features for future development:
- [ ] Map visualization with incident markers
- [ ] Image upload support
- [ ] Incident categories/tags
- [ ] Search and filter functionality
- [ ] User authentication
- [ ] Export to CSV/PDF

## Troubleshooting

### Common Issues

**Port already in use**: Change the port number in `app.run()`
```python
app.run(debug=True, port=5002)
```

**Database not found**: The application will create the database automatically on first run

**Permission errors**: Ensure the `static/uploads` directory has write permissions

## License

This project is open source and available under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues, questions, or contributions, please open an issue in the repository or contact the maintainers.