import { NextRequest, NextResponse } from 'next/server'

export async function GET(
  request: NextRequest,
  { params }: { params: { slug?: string[] } }
) {
  const path = params.slug ? params.slug.join('/') : ''
  const searchParams = request.nextUrl.searchParams.toString()
  const backendUrl = `http://localhost:8055/api/v1/${path}${searchParams ? '?' + searchParams : ''}`
  
  try {
    const response = await fetch(backendUrl, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    })
    
    const data = await response.json()
    return NextResponse.json(data, { status: response.status })
  } catch (error) {
    console.error('Proxy request failed:', error)
    return NextResponse.json({ error: 'Proxy request failed' }, { status: 500 })
  }
}

export async function POST(
  request: NextRequest,
  { params }: { params: { slug?: string[] } }
) {
  const path = params.slug ? params.slug.join('/') : ''
  const backendUrl = `http://localhost:8055/api/v1/${path}`
  
  try {
    const body = await request.json()
    const response = await fetch(backendUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(body),
    })
    
    const data = await response.json()
    return NextResponse.json(data, { status: response.status })
  } catch (error) {
    console.error('Proxy request failed:', error)
    return NextResponse.json({ error: 'Proxy request failed' }, { status: 500 })
  }
}

export async function PUT(
  request: NextRequest,
  { params }: { params: { slug?: string[] } }
) {
  const path = params.slug ? params.slug.join('/') : ''
  const backendUrl = `http://localhost:8055/api/v1/${path}`
  
  try {
    const body = await request.json()
    const response = await fetch(backendUrl, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(body),
    })
    
    const data = await response.json()
    return NextResponse.json(data, { status: response.status })
  } catch (error) {
    console.error('Proxy request failed:', error)
    return NextResponse.json({ error: 'Proxy request failed' }, { status: 500 })
  }
}

export async function DELETE(
  request: NextRequest,
  { params }: { params: { slug?: string[] } }
) {
  const path = params.slug ? params.slug.join('/') : ''
  const backendUrl = `http://localhost:8055/api/v1/${path}`
  
  try {
    const response = await fetch(backendUrl, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
      },
    })
    
    const data = await response.json()
    return NextResponse.json(data, { status: response.status })
  } catch (error) {
    console.error('Proxy request failed:', error)
    return NextResponse.json({ error: 'Proxy request failed' }, { status: 500 })
  }
}