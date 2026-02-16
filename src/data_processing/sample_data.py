# ============================================================================
# Sample Data Generator - Create sample documents for development
# ============================================================================
# Purpose: Generate sample documents for testing the data pipeline
#          without needing to download large external datasets
# This is useful for:
#   - Development and testing the pipeline
#   - Validating chunking and processing logic
#   - Quick prototyping without external dependencies
# ============================================================================

# Import JSON for structured data handling
import json
# Import logging for tracking operations
import logging
# Import pathlib for cross-platform file paths
from pathlib import Path

# Import configuration from config module
from .config import RAW_DATA_DIR

# ============================================================================
# SETUP LOGGING
# ============================================================================
# Configure logging to track what's happening during data creation
logging.basicConfig(
    level=logging.INFO,  # Show INFO level and above
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'  # Format for log messages
)
logger = logging.getLogger(__name__)  # Get logger for this module


# ============================================================================
# SAMPLE DOCUMENTS
# ============================================================================
# Collection of sample documents to use for development and testing
# These cover various topics relevant to a knowledge assistant

SAMPLE_DOCUMENTS = [
    {
        # Document 1: Remote Work Policy
        'filename': 'remote_work_policy.txt',  # Name of the file
        'content': """
REMOTE WORK POLICY - COMPANY HANDBOOK 2026

1. OVERVIEW
Our company supports flexible work arrangements for employees who meet eligibility criteria.
Remote work promotes work-life balance and can increase productivity for suitable roles.

2. ELIGIBILITY
- Must have completed probation period (6 months minimum)
- Role must be compatible with remote work (non-customer-facing role preferred)
- Manager approval required
- Performance rating must be "Meets Expectations" or higher

3. WORK ARRANGEMENT OPTIONS
a) Fully Remote: Work from home full-time
b) Hybrid: 2-3 days office, 2-3 days remote (must have dedicated desk)
c) Ad-hoc Remote: Up to 2 days per week, schedule with manager

4. REMOTE WORK REQUIREMENTS
- High-speed internet connection (minimum 25 Mbps download)
- Dedicated workspace free from distractions
- Company-provided laptop (required, no personal devices)
- VPN connection mandatory for accessing company systems
- Work hours: 9 AM to 5 PM in your timezone (can discuss flexibility)

5. COMMUNICATION EXPECTATIONS
- Respond to messages within 2 hours during work hours
- Attend all scheduled meetings on time
- Daily standups at 10 AM (asynchronous alternative available)
- Video call required for all one-on-ones and team meetings

6. EQUIPMENT AND SETUP
- Laptop: Company provides and maintains
- Monitor, keyboard, mouse: Company reimburses up to $500 one-time
- Internet: Company provides $50/month allowance
- Phone: Company provides mobile phone/allowance

7. EXPENSE REIMBURSEMENT
- Home office setup: One-time allowance of $500
- Internet bonus: $50 per month
- Monthly usage: $100 allocation for utilities/rent contribution
- All expenses require manager pre-approval

8. VACATION AND TIME OFF
- Remote workers receive same PTO as office workers
- Must notify team at least 48 hours in advance
- Mark calendar as "Out of Office" when remote from unusual location

9. PERFORMANCE METRICS
Remote workers evaluated on:
- Quality of output (same standards as office workers)
- Meeting deadlines
- Communication effectiveness
- Project completion

10. POLICY CHANGES
- This policy subject to change based on business needs
- 30-day notice required for major changes
- Employees can request policy review annually
- Contact HR for any questions or exceptions

Last Updated: January 2026
Next Review: January 2027
        """
    },
    {
        # Document 2: Health and Wellness Benefits
        'filename': 'health_benefits.txt',
        'content': """
HEALTH AND WELLNESS BENEFITS GUIDE

1. MEDICAL INSURANCE
Our company offers comprehensive health insurance plans:
- Bronze Plan: Lower premiums, higher deductibles
- Silver Plan: Moderate premiums and deductibles (most popular)
- Gold Plan: Higher premiums, lower deductibles and copays
- Platinum Plan: Premium coverage with minimal out-of-pocket costs

All plans include:
- Preventive care (100% covered, no deductible)
- Doctor visits ($25 copay for in-network providers)
- Hospitalization (covered after deductible)
- Emergency care (covered 24/7)

2. DENTAL AND VISION CARE
- Dental: 100% preventive, 80% basic, 50% major procedures
- Vision: $150 annual allowance for glasses/contacts, annual eye exam covered
- Orthodontics: 50% coverage up to $2,000 lifetime maximum

3. MENTAL HEALTH SUPPORT
- 10 free counseling sessions per year with licensed therapist
- Stress management and meditation apps provided free
- Confidential hotline: 1-800-HEALTH-1
- Coaching programs for anxiety and depression management

4. FITNESS AND WELLNESS
- Gym membership: $50/month company subsidy (you pay difference)
- Yoga classes: Free on-site classes Tuesday and Thursday
- Nutrition counseling: 4 free sessions annually
- Health screenings: Annual flu shots and health assessments (free)

5. PRESCRIPTIONS
- Generic medications: $10 copay, 90-day supply available
- Brand-name medications: $30 copay
- Specialty medications: 20% coinsurance after deductible

6. FAMILY PLANNING
- Fertility treatments: 50% coverage up to $20,000
- Prenatal and postnatal care: 100% covered
- Childcare assistance: Dependent care FSA account available
- Parental leave: 12 weeks paid + 8 weeks unpaid

7. WELLNESS PROGRAMS
- Weight management programs: Free online courses
- Smoking cessation: Free nicotine replacement and counseling
- Preventive care incentives: Earn rewards for health screenings
- Employee Assistance Program (EAP): Free counseling and legal services

8. ENROLLMENT
- Annual enrollment: November 1-15
- Life event changes: You have 30 days to notify HR
- New employees: Enroll within 30 days of hire date

9. DEPENDENT COVERAGE
- Spouse: Can be added (same cost as employee)
- Children: Covered until age 26 (or older if disabled)
- Domestic partners: Must complete registration with HR

10. CLAIMS AND APPEALS
- Submit claims within 30 days of service
- Claims processed within 15 business days
- Dispute resolution available through plan administrator

Effective Date: January 1, 2026
Insurance Provider: BlueShield Healthcare
Benefits Coordinator: benefits@company.com

        """
    },
    {
        # Document 3: Vacation and PTO Policy
        'filename': 'pto_policy.txt',
        'content': """
PAID TIME OFF (PTO) AND VACATION POLICY

1. PTO ALLOWANCE BY TENURE
Years of Service | Annual PTO Days
0-2 years        | 15 days
2-5 years        | 20 days
5+ years         | 25 days
10+ years        | 30 days

2. TYPES OF PAID TIME OFF
a) Vacation: Personal time for rest and relaxation
b) Sick Leave: Medical appointments and illness (no limit, requires documentation after 3 days)
c) Personal Days: Use as you see fit (3 days annually)
d) Floating Holidays: Use on days meaningful to you (2 days annually)

3. NATIONAL HOLIDAYS
The following holidays are paid days off:
- New Year's Day (January 1)
- Martin Luther King Jr. Day (Third Monday in January)
- Presidents' Day (Third Monday in February)
- Memorial Day (Last Monday in May)
- Independence Day (July 4)
- Labor Day (First Monday in September)
- Thanksgiving (Fourth Thursday in November)
- Day after Thanksgiving
- Christmas Day (December 25)

International offices may observe local holidays instead.

4. REQUEST PROCESS
- Submit PTO request at least 2 weeks in advance (4 weeks for vacation longer than 5 days)
- Use HR system to request (email backup ok)
- Manager review and approval
- Confirm receipt of approval
- Email team with details before PTO starts

5. APPROVAL CRITERIA
- Based on business needs and team coverage
- Complex projects: Requires additional planning/notice
- Vacation blackout dates: None, but critical periods require more notice
- Multiple requests: Approved on first-come-first-served basis

6. ACCRUAL AND CARRYOVER
- PTO accrues monthly (1/12 of annual allowance)
- Maximum carryover: 5 days to next year
- Unused days may be bought back (max 10 days annually) at employee's request
- Upon separation: Unused PTO (up to accrual year) is paid out

7. SICK LEAVE
- Does not require advance notice (inform manager as soon as possible)
- Doctor's note required if 3+ consecutive days
- Family care: Can use sick leave for dependent's medical needs
- No documentation required for 1-2 day absences

8. PARENTAL LEAVE
- Birth parent: 12 weeks paid, 8 weeks unpaid (total 20 weeks)
- Non-birth parent: 4 weeks paid, 4 weeks unpaid (total 8 weeks)
- Adoption: 6 weeks paid, 4 weeks unpaid
- Job protection guaranteed
- Health insurance continues during leave

9. BEREAVEMENT LEAVE
- Immediate family (spouse, child, parent, sibling): 5 days paid leave
- Extended family (grandparent, in-law): 3 days paid leave
- Out-of-state travel: Additional 1-2 days may be approved

10. SABBATICAL (For 10+ year employees)
- Eligible for unpaid sabbatical after 10 years of service
- Duration: Up to 3 months
- Job position guaranteed upon return
- Seniority maintained

11. RETURN TO WORK
- Employee must return to work on date specified
- If unable to return, notify HR immediately
- Extended absences: Separate policy applies

12. POLICY CHANGES
- This policy is at company discretion
- Changes with 30-day notice
- Employees retain accrued PTO upon policy changes

Contact HR for detailed questions: hr@company.com
Last Updated: January 15, 2026

        """
    },
    {
        # Document 4: Professional Development Policy
        'filename': 'professional_development.txt',
        'content': """
PROFESSIONAL DEVELOPMENT AND LEARNING POLICY

1. COMMITMENT TO LEARNING
Our company invests in employee development through:
- Training budgets
- Conference attendance
- Certification support
- Internal skill-sharing programs

2. ANNUAL LEARNING BUDGET
- All employees: $1,500 per year for professional development
- Managers and above: $2,500 per year
- Executive level: $5,000 per year
- Budget resets January 1st
- Unused budget does not carry over

3. ELIGIBLE EXPENSES
- Online courses and certifications
- Conference registration and travel
- Books and learning materials
- Training workshops and seminars
- Certification exam fees
- Mentorship programs
- Industry memberships
- Tuition reimbursement (up to $5,000 per degree year)

4. APPROVAL PROCESS
- Submit request to direct manager
- Manager reviews relevance to role and career growth
- Finance approval for budgets over $1,000
- Timeline: Submit 2 weeks before course start date

5. TUITION REIMBURSEMENT
- Degree: Requires employer sponsorship form
- Minimum grade: B (3.0 GPA) for reimbursement
- Reimbursement: 100% for degree related to role
- Commitment: Must stay with company 2 years post-completion
- Repayment: If you leave before 2 years, pro-rata repayment required

6. CONFERENCE ATTENDANCE
- Annual limit: 2 conferences per person
- Manager pre-approval required
- Company covers: Registration, travel, accommodation
- Expectation: Share learnings with team upon return

7. INTERNAL LEARNING
- Monthly lunch-and-learn sessions (voluntary)
- Skill-sharing within teams (encouraged)
- Cross-training opportunities (manager facilitated)
- Leadership development programs (promoted employees)

8. MENTORSHIP
- Formal mentorship program available
- Internal mentors: No cost
- External mentors: Covered by learning budget
- Duration: 6-12 months typical

9. CERTIFICATIONS
- Technical certifications: Fully covered
- Professional certifications: Covered with pre-approval
- Exam retakes: Covered once, employee pays for additional attempts
- Renewal fees: Covered if relevant to role

10. TIME FOR LEARNING
- Up to 4 hours per week during work hours for learning activities
- Online courses: Can do during flex time
- Certification prep: May take time off for intensive study (manager discretion)
- Conference: Full days off provided

11. EXPECTATIONS
- Apply learnings to current role
- Share knowledge with team
- Evaluate effectiveness of training
- Consider role growth opportunities

12. CAREER DEVELOPMENT DISCUSSIONS
- Quarterly check-ins with manager
- Annual career development review
- Individual Development Plan (IDP)
- Succession planning for senior roles

13. SCHOLARSHIP PROGRAM
- Employees can nominate promising candidates for scholarships
- Company awards 5 scholarships per year
- $5,000 per scholarship for education of choice
- Available to employee families and community

Contact HR for Learning and Development: learning@company.com
Last Updated: February 1, 2026

        """
    },
    {
        # Document 5: Code of Conduct
        'filename': 'code_of_conduct.txt',
        'content': """
COMPANY CODE OF CONDUCT

1. ETHICAL BEHAVIOR
All employees are expected to:
- Act with integrity and honesty in all dealings
- Comply with all applicable laws and regulations
- Maintain confidentiality of company and customer information
- Report violations of policies or laws
- Refuse bribes, kickbacks, or improper payments

2. WORKPLACE CONDUCT
- Treat all colleagues with respect and professionalism
- Zero tolerance for harassment, discrimination, or bullying
- Maintain professional communication
- Respect diversity and inclusion
- Follow company dress code guidelines

3. CONFLICT OF INTEREST
Disclose any situations where:
- You have financial interest in company decision
- Family member works with you or is your direct report
- You receive gifts from customers or vendors (value > $50)
- You have outside employment affecting your role
- You are involved in competitor organizations

4. CONFIDENTIALITY
- Company information is strictly confidential
- Do not share customer data or trade secrets
- Social media: Never discuss company business without approval
- Non-disclosure agreements: Must be signed and honored
- After employment: Confidentiality obligations continue

5. COMPANY PROPERTY
- Company equipment: Use for business purposes only
- Personal use: Limited, must not interfere with work
- Data privacy: Protect all company and customer data
- Intellectual property: All work belongs to company
- Return all property upon employment termination

6. ANTI-DISCRIMINATION AND HARASSMENT
Prohibited conduct:
- Discrimination based on race, color, religion, sex, gender, national origin, age, disability, sexual orientation, gender identity, veteran status, or any protected status
- Sexual harassment: Unwelcome sexual advances, requests for sexual favors, offensive sexual comments
- Hostile work environment: Behavior that creates intimidating, hostile, or offensive environment
- Retaliation: Action taken against anyone for reporting violations

7. SUBSTANCE ABUSE POLICY
- Illegal drugs: Zero tolerance - strict prohibition
- Alcohol: No alcohol at workplace (except company events)
- Marijuana: Prohibited, including legal recreational marijuana
- Prescription drugs: Only as prescribed, disclose if affects safety
- Drug testing: May be required for certain positions or after incidents

8. TECHNOLOGY USE
- Company systems: Provided for business use primarily
- Monitoring: Company may monitor email and internet activity
- Personal use: Limited, must not impact productivity
- Software: Only use licensed software
- Social media: Use personal judgment
- Password security: Change regularly, never share

9. GIFTS AND ENTERTAINMENT
- Gifts under $50: Acceptable if properly documented
- Gifts over $50: Requires HR approval
- Cash gifts: Never acceptable
- Entertainment: Only for legitimate business purposes
- Vendors/customers: Cannot accept lavish gifts or entertainment

10. VENDOR AND CUSTOMER RELATIONS
- Fair dealing with all vendors and customers
- No collusion or corruption
- All transactions documented and transparent
- Conflicts of interest disclosed
- Professional relationships maintained

11. REPORTING VIOLATIONS
- Report to direct manager, HR, or Compliance hotline
- Multiple reporting channels available
- No retaliation for good faith reporting
- Investigation conducted promptly and confidentially
- Outcomes communicated appropriately

12. DISCIPLINARY ACTION
Violations may result in:
- Verbal warning
- Written warning
- Suspension
- Termination
- Legal action if applicable

13. REVIEW AND ACKNOWLEDGMENT
- All employees must review this code
- Acknowledgment required within 30 days of hire
- Annual review required
- Updates communicated via email and portal

Violations hotline: ethics@company.com or 1-800-ETHICS-1
Last Updated: March 2026

        """
    }
]


# ============================================================================
# UTILITY FUNCTION TO CREATE SAMPLE DATA
# ============================================================================
def create_sample_documents(output_dir: Path = RAW_DATA_DIR) -> None:
    """
    Create sample documents in the raw data directory
    
    Args:
        output_dir (Path): Directory where documents will be saved
    """
    # Convert to Path object if string is passed
    output_dir = Path(output_dir)
    
    # Create directory if it doesn't exist
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Log that we're creating sample documents
    logger.info(f"Creating {len(SAMPLE_DOCUMENTS)} sample documents in {output_dir}")
    
    # Iterate through each sample document
    for doc in SAMPLE_DOCUMENTS:
        # Get the filename from document metadata
        filename = doc['filename']
        # Get the content from document metadata
        content = doc['content']
        
        # Create full path for output file
        file_path = output_dir / filename
        
        try:
            # Open file in write mode with UTF-8 encoding
            with open(file_path, 'w', encoding='utf-8') as f:
                # Write document content to file
                f.write(content)
            
            # Log successful creation
            logger.info(f"Created sample document: {filename}")
            
        except Exception as e:
            # Log any errors that occur
            logger.error(f"Error creating sample document {filename}: {str(e)}")
    
    # Log summary of all created documents
    logger.info(f"Successfully created all {len(SAMPLE_DOCUMENTS)} sample documents")


# ============================================================================
# MAIN FUNCTION
# ============================================================================
if __name__ == "__main__":
    """
    Entry point for this module
    Creates sample documents when run directly
    """
    # Call function to create sample documents
    create_sample_documents()
